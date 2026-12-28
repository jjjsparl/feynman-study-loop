# Changelog

## [1.0.0] - 2026-12-27

### Added
- Universal `SKILL.md` following the Agent Skills Open Standard (compatible with Gemini, Claude Code, Codex, Cursor, and OpenClaw).
- Full 5-step pull-based Feynman learning engine:
  - Step -1: Pre-Flight Cloud Ingestion (archives syllabus and teaching materials into the cloud ledger before starting).
  - Step 0: Node Map First (prevents dumping dense lectures all at once).
  - Step 1: ELI5 Metaphor-First Input (Mechanism -> Metaphor -> Failure Boundary -> Formal Terms).
  - Step 2: Feynman Reverse Teaching with Red/Yellow/Green diagnosis, targeted probing, and Auto-Advance on clearance.
  - Step 3: Stage 3 Cold-Start Blind-Spot Cards + Dual Cloud/Local Sync with offline fallback and multi-track separation (`学习专题` / `Study Track`).
- Zero-dependency Python 3 CLI (`feynman-loop`) for installing the skill, scaffolding new study packs, validating courseware Markdown, and exporting 3-tab Google Sheets CSV templates.
- Bilingual (`EN` / `中文`) documentation, JSON ledger schema, courseware template, and a runnable 3-node demo module.
