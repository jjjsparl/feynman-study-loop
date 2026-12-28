#!/usr/bin/env python3
"""Zero-dependency CLI for feynman-study-loop."""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import os
import re
import shutil
import sys
from pathlib import Path
from typing import Any

TARGET_DIRS = {
    "gemini": Path.home() / ".gemini" / "skills" / "feynman-study-loop",
    "claude": Path.home() / ".claude" / "skills" / "feynman-study-loop",
    "codex": Path.home() / ".codex" / "skills" / "feynman-study-loop",
    "cursor": Path.home() / ".cursor" / "skills" / "feynman-study-loop",
    "openclaw": Path.home() / ".openclaw" / "skills" / "feynman-study-loop",
}


def find_repo_root() -> Path:
    """Locate the package root containing SKILL.md and templates/."""
    here = Path(__file__).resolve()
    for parent in [here.parent, here.parent.parent, here.parent.parent.parent]:
        if (parent / "SKILL.md").is_file():
            return parent
    pkg_data = here.parent / "data"
    if (pkg_data / "SKILL.md").is_file():
        return pkg_data
    raise FileNotFoundError("Could not locate SKILL.md in package or repository root.")


def cmd_install(args: argparse.Namespace) -> int:
    root = find_repo_root()
    skill_src = root / "SKILL.md"
    targets: list[Path] = []
    if args.target == "all":
        targets = list(TARGET_DIRS.values())
    elif args.target in TARGET_DIRS:
        targets = [TARGET_DIRS[args.target]]
    else:
        custom = Path(args.target).expanduser().resolve()
        if custom.name != "feynman-study-loop":
            custom = custom / "feynman-study-loop"
        targets = [custom]

    for dst in targets:
        dst.mkdir(parents=True, exist_ok=True)
        shutil.copy2(skill_src, dst / "SKILL.md")
        print(f"[installed] {dst / 'SKILL.md'}")
    return 0


def cmd_init(args: argparse.Namespace) -> int:
    root = find_repo_root()
    out_dir = Path(args.project_dir).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    templates_dir = root / "templates"
    if not templates_dir.is_dir():
        templates_dir = root

    course_tpl = templates_dir / "course_module_template.md"
    log_tpl = templates_dir / "cold_start_review_log.md"

    target_course = out_dir / "01_course_module.md"
    target_log = out_dir / "99_COLD_START_REVIEW_LOG.md"

    if course_tpl.is_file() and not target_course.exists():
        text = course_tpl.read_text(encoding="utf-8").replace("<课程主题名称>", args.track)
        target_course.write_text(text, encoding="utf-8")
        print(f"[created] {target_course}")
    if log_tpl.is_file() and not target_log.exists():
        text = log_tpl.read_text(encoding="utf-8").replace("<课包名称>", args.track)
        target_log.write_text(text, encoding="utf-8")
        print(f"[created] {target_log}")
    return 0


def parse_courseware_markdown(md_path: Path) -> dict[str, Any]:
    """Parse a Feynman courseware Markdown file into structured nodes."""
    text = md_path.read_text(encoding="utf-8")
    title_match = re.search(r"^#\s+(?:课包\s*(\d+)[：:]\s*)?(.+)$", text, re.MULTILINE)
    pack_num = title_match.group(1) if (title_match and title_match.group(1)) else "01"
    pack_title = title_match.group(2).strip() if title_match else md_path.stem

    node_pattern = re.compile(r"^##\s+节点\s*([\w.\-]+)[：:|｜]\s*(.+)$", re.MULTILINE)
    matches = list(node_pattern.finditer(text))
    nodes: list[dict[str, str]] = []

    for idx, m in enumerate(matches):
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        body = text[start:end]

        def extract_bullet(label: str) -> str:
            pat = re.compile(
                rf"\*\*{re.escape(label)}[^\*]*\*\*[：:]?\s*(.*?)(?=\n\*\s+\*\*|\n###|\n##|\Z)",
                re.DOTALL,
            )
            found = pat.search(body)
            if not found:
                return ""
            cleaned = re.sub(r"\s+", " ", found.group(1)).strip(" -*")
            return cleaned

        mechanism = extract_bullet("底层机制")
        metaphor = extract_bullet("推荐比喻锚点")
        boundary = extract_bullet("比喻失效边界")
        terms = extract_bullet("必须挂接的正式术语") or extract_bullet("核心术语")
        probe = extract_bullet("🔴")

        nodes.append(
            {
                "pack_num": pack_num,
                "pack_title": pack_title,
                "node_id": m.group(1).strip(),
                "node_title": m.group(2).strip(),
                "mechanism": mechanism,
                "metaphor_boundary": f"{metaphor} 失效边界：{boundary}".strip() if boundary else metaphor,
                "terms": terms,
                "probe": probe,
            }
        )

    return {"pack_num": pack_num, "pack_title": pack_title, "nodes": nodes}


def cmd_validate(args: argparse.Namespace) -> int:
    ok = True
    for raw_path in args.files:
        p = Path(raw_path).expanduser().resolve()
        if not p.is_file():
            print(f"[FAIL] File not found: {p}")
            ok = False
            continue
        parsed = parse_courseware_markdown(p)
        nodes = parsed["nodes"]
        if not nodes:
            print(f"[FAIL] {p.name}: No '## 节点 X.X：...' sections found.")
            ok = False
            continue
        missing_fields = []
        for n in nodes:
            for key in ("mechanism", "metaphor_boundary", "terms", "probe"):
                if not n[key]:
                    missing_fields.append(f"{n['node_id']}.{key}")
        if missing_fields:
            print(f"[WARN] {p.name}: parsed {len(nodes)} nodes, missing optional/expected fields: {', '.join(missing_fields)}")
        else:
            print(f"[PASS] {p.name}: {len(nodes)} nodes validated cleanly.")
    return 0 if ok else 1


def cmd_export_sheets(args: argparse.Namespace) -> int:
    out_dir = Path(args.out_dir).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    all_nodes: list[dict[str, str]] = []
    for raw_path in args.courseware:
        p = Path(raw_path).expanduser().resolve()
        parsed = parse_courseware_markdown(p)
        all_nodes.extend(parsed["nodes"])

    # 1. Progress Dashboard CSV
    progress_csv = out_dir / "01_progress_dashboard.csv"
    with progress_csv.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["学习专题", "课包编号", "课包主题", "节点编号", "节点名称", "状态", "通关日期", "48h复测状态"])
        for n in all_nodes:
            w.writerow([args.track, n["pack_num"], n["pack_title"], n["node_id"], n["node_title"], "未开始", "", ""])

    # 2. Cold-Start Review Cards CSV
    cards_csv = out_dir / "02_cold_start_cards.csv"
    with cards_csv.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow([
            "日期",
            "学习专题",
            "课包",
            "节点",
            "已掌握核心",
            "有效比喻与边界",
            "曾踩过的坑与校准点",
            "隔天冷启动盲区题（零提示）",
            "48h复测结果",
            "本地同步状态",
        ])

    # 3. Courseware Library CSV
    library_csv = out_dir / "03_courseware_library.csv"
    with library_csv.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow([
            "学习专题",
            "课包编号",
            "课包主题",
            "节点编号",
            "节点名称",
            "底层机制与止损线",
            "比喻锚点与失效边界",
            "正式术语",
            "红色误区与追问探针",
        ])
        for n in all_nodes:
            w.writerow([
                args.track,
                n["pack_num"],
                n["pack_title"],
                n["node_id"],
                n["node_title"],
                n["mechanism"],
                n["metaphor_boundary"],
                n["terms"],
                n["probe"],
            ])

    print(f"[exported] {progress_csv} ({len(all_nodes)} nodes)")
    print(f"[exported] {cards_csv}")
    print(f"[exported] {library_csv} ({len(all_nodes)} nodes)")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="feynman-loop",
        description="Feynman Study Loop CLI — install skill, scaffold course packs, validate Markdown, and export 3-tab Google Sheets CSVs.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_inst = sub.add_parser("install", help="Install SKILL.md into an agent skill directory.")
    p_inst.add_argument(
        "--target",
        default="gemini",
        help="Target agent (gemini, claude, codex, cursor, openclaw, all) or custom path.",
    )
    p_inst.set_defaults(func=cmd_install)

    p_init = sub.add_parser("init", help="Scaffold a new local Feynman study pack.")
    p_init.add_argument("project_dir", help="Directory to create the study pack in.")
    p_init.add_argument("--track", default="My Study Track", help="Name of the study track.")
    p_init.set_defaults(func=cmd_init)

    p_val = sub.add_parser("validate", help="Validate courseware Markdown files against the Feynman schema.")
    p_val.add_argument("files", nargs="+", help="Courseware Markdown file(s) to validate.")
    p_val.set_defaults(func=cmd_validate)

    p_exp = sub.add_parser("export-sheets", help="Export 3 UTF-8-BOM CSV tabs ready for Google Sheets import.")
    p_exp.add_argument("out_dir", help="Output directory for the 3 CSV files.")
    p_exp.add_argument("--track", default="My Study Track", help="Study track name (学习专题).")
    p_exp.add_argument("courseware", nargs="*", help="Optional courseware Markdown files to pre-populate.")
    p_exp.set_defaults(func=cmd_export_sheets)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
