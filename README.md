# Feynman Study Loop (`feynman-study-loop`)

A pull-based, anti-sycophancy deep learning **Agent Skill + Zero-Dependency Python CLI** that turns dense courseware, books, slides, or unfamiliar subjects into durable mastery.

> **中文简介**：一套可直接上架开源库、兼容主流 AI Agent（Gemini / Claude Code / Codex / Cursor / OpenClaw）的**费曼深度学习全流程安装包**。内置「开课前云端教材入库 → 节点地图按需拉取 → ELI5 日常比喻与失效边界 → 费曼反向教学红黄绿诊断 → 通关自动顺延 → 24–72h 零提示冷启动盲区卡片 + 云端/本地双端同步（支持多专题隔离与离线兜底）」。

## Why This Exists

Most AI study sessions fail for three reasons:
1. **Lecture Dumping**: Summarizing an entire 40-page deck at once creates an illusion of competence.
2. **Sycophantic Quizzing**: Generic "Great explanation!" replies hide inverted causality and jargon recitation.
3. **Device Fragmentation**: Notes trapped on an offline desktop break momentum when you study on mobile.

`feynman-study-loop` fixes all three with a strict 5-step loop and a 3-tab multi-track ledger.

## The 5-Step Workflow

| Step | Name | What Happens |
| :--- | :--- | :--- |
| **-1** | **Pre-Flight Cloud Ingestion** | Archives the syllabus & teaching materials into the cloud ledger's `课件教材库` tab and registers real node names in `学习进度看板` before teaching starts. |
| **0** | **Node Map First** | Breaks dense material into 3–6 nodes with dependency links. Never dumps all content at once. |
| **1** | **ELI5 Metaphor-First** | Explains strictly one node: Plain Mechanism -> Everyday Metaphor -> Where the Metaphor Breaks -> Formal Terms. |
| **2** | **Feynman Reverse Teaching** | User teaches the node back in 1–3 sentences. Agent diagnoses with 🔴 Red / 🟡 Yellow / 🟢 Green, probes misconceptions, and **auto-advances** once cleared. |
| **3** | **Cold-Start Card & Dual Sync** | Turns real friction points into hint-free 24–72h cold-start questions. Syncs to both cloud spreadsheet (separated by `学习专题`) and local Markdown log (falls back to cloud-only when desktop is offline). |

## Quick Start

### 1. Install the Agent Skill (1 command)

Clone or unzip this repository, then run the cross-platform installer (Python 3.9+, zero third-party packages required):

```bash
# Install into Gemini, Claude Code, Codex, Cursor, or OpenClaw
python3 scripts/install.py --target gemini
# Or install to a custom directory:
python3 scripts/install.py --target /path/to/your/skills/folder
```

Or install the full CLI package via `pip`:

```bash
pip install .
feynman-loop install --target gemini
```

### 2. Scaffold a New Study Pack & Export Google Sheets Templates

```bash
# Create a local study pack folder with templates and review log
feynman-loop init ./my-study-pack --track "System Design"

# Validate your courseware Markdown structure
feynman-loop validate ./examples/01_http_and_api_fundamentals.md

# Export 3 ready-to-import UTF-8-BOM CSV tabs for Google Sheets
feynman-loop export-sheets --track "HTTP Fundamentals" ./sheets-export ./examples/01_http_and_api_fundamentals.md
```

Import the 3 generated CSVs into a single Google Sheet (one tab each):
1. `学习进度看板` (Progress Dashboard — add `=COUNTIF(...)` summary KPIs)
2. `冷启动盲区卡片` (Cold-Start Recall Cards — separated by `学习专题`)
3. `课件教材库` (Courseware Library — structured syllabus accessible from mobile/web)

### 3. Ready-to-Use Prompts

- **Standard Mode (First Pass)**:
  > 帮我用 `feynman-study-loop` 学这份课件。先将教材归档进云端台账的「课件教材库」，然后给我节点地图并从第一个节点开始。
- **Direct Red-Flag Stress Test (Skip Stage 1)**:
  > 这份课件我大概有概念了，跳过讲解，直接按节点地图开始费曼反向教学，专拿红色误区探针拷问我。
- **24–72h Cold-Start Recall (Fresh Chat)**:
  > Paste 1–3 questions from your `冷启动盲区卡片` tab into a **brand-new blank chat** and answer from memory without hints.

## Repository Structure

```text
feynman-study-loop/
├── SKILL.md                              # Universal Agent Skill (Agent Skills Open Standard)
├── README.md                             # Bilingual overview & quick start
├── LICENSE                               # MIT License
├── CHANGELOG.md                          # Version history
├── pyproject.toml                        # Python packaging & CLI entry point
├── src/feynman_study_loop/
│   ├── __init__.py
│   └── cli.py                            # Zero-dependency CLI (install / init / validate / export-sheets)
├── scripts/
│   └── install.py                        # Standalone cross-platform skill installer
├── templates/
│   ├── course_module_template.md         # Standard courseware authoring template
│   ├── cold_start_review_log.md          # Local Markdown review log template
│   └── cloud_ledger_schema.json          # 3-tab Cloud Ledger JSON schema
├── examples/
│   └── 01_http_and_api_fundamentals.md   # Runnable 3-node example courseware
└── tests/
    └── test_cli.py                       # Unit test suite (stdlib unittest)
```

## Running Tests

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## License

MIT
