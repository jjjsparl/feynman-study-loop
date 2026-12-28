---
name: feynman-study-loop
description: Pull-based deep learning workflow for studying courseware, slides, PDFs, papers, or unfamiliar subjects. Pre-ingests courseware into a cloud syllabus library before starting, breaks long material into a node map first, expands one node at a time with ELI5 metaphor-first explanations, runs Feynman reverse teaching with red/yellow/green diagnosis, captures follow-up questions as context-free cold-start prompts, dual-syncs cleared nodes to a cloud spreadsheet (separated by study track) and local Markdown log, and auto-advances to the next node upon clearance. Use whenever the user uploads or pastes study materials and asks to learn deeply ("带我学这个课件", "深度学习", "费曼学习", "先讲再考我", "反向教学", "考考我", "feynman study") or wants to master a new topic without getting tripped up by jargon.
---
# feynman-study-loop

A pull-based study loop that turns dense courseware or unfamiliar concepts into durable understanding. Before starting a new course or track, it pre-ingests the structured syllabus and core teaching material into the user's cloud spreadsheet so sessions stay seamless across mobile and desktop. It then opens with a compact node map, expands one node at a time with everyday metaphors before formal jargon, flips roles for Feynman reverse teaching with a Red/Yellow/Green rubric, dual-syncs cold-start recall cards to cloud + local, and auto-advances to the next node upon clearance.

## When to Use

- The user uploads, pastes, or points to courseware, slides, PDFs, lecture notes, books, or articles and asks to learn them deeply.
- The user triggers phrases like "带我学这个课件", "深度学习", "费曼学习", "先讲再考我", "反向教学", "用大白话教我再考我", or "teach me with the Feynman loop".
- The user wants to master an unfamiliar discipline where early-stage jargon is confusing and needs a bridge from everyday intuition to formal terminology.
- Note: If the user only wants a quick one-off plain-language explanation without being quizzed, do not force Stage 2. If the user says "直接考考我" or "直接反向教学", skip Stage 1 and start at Stage 2.

## Steps

### -1. Pre-Flight Cloud Ingestion (Before Starting Any New Track or Courseware)

- Whenever the user starts a new Feynman study track or provides new courseware/chapters that are not yet archived in the cloud spreadsheet, **process and store the structured courseware first** before teaching:
  1. Register all nodes under their **`学习专题` (Study Track)** in the cloud spreadsheet's **`学习进度看板` (Progress Dashboard)** tab with real node names.
  2. Write each node's structured core teaching material (underlying mechanism, metaphor + failure boundary, formal terms, red-flag misconceptions & probing questions) into the **`课件教材库` (Courseware Library)** tab.
- This ensures the full syllabus and teaching material remain accessible across mobile, web, and offline-desktop sessions without needing to re-upload files.

### 0. Node Map First (Pull-Based Scope, Never Dump All)

- If the material is long or dense (multiple slides, chapters, or concepts), **do NOT explain all nodes at once**.
- Output ONLY a compact **Node Map** of 3 to 6 core modules:
  - Module name
  - 1 plain-language sentence stating **what problem it solves / why it exists**
  - Key dependency link if one node depends on another
- Invite the user to pick which node to pull first (or if the user explicitly says "开始" / "开始下一章" / "start", immediately launch Stage 1 of the first node right below the Node Map). Teach **strictly one node at a time**.

### 1. Stage 1: ELI5 Metaphor-First Input (On the Pulled Node Only)

Explain only the currently pulled node using this exact progression:

- **Mechanism Before Jargon**: Start by describing what actually happens in plain, everyday spoken language. Avoid opening with textbook definitions.
- **Everyday Metaphor**: Anchor the mechanism to something concrete from daily life (cooking, traffic, banking, logistics, etc.).
- **Where the Metaphor Breaks**: Add 1 to 2 short lines explaining where the analogy stops being accurate, so the user does not build a false mental model.
- **Attach the Formal Terms**: Only after the intuition is clear, map the everyday description back to the exact technical terms used in the courseware.

Welcome clarifying follow-up questions freely — **silently note every substantive follow-up question the user asks to actually understand the node**, because those mark real friction points. Once it clicks, invite the user into Stage 2: ask them to explain the node back in 1 to 3 plain sentences, as if teaching a friend who knows nothing about the field.

### 2. Stage 2: Feynman Reverse Teaching and Diagnosis

When the user teaches the node back, act as an attentive, slightly skeptical student and diagnose their explanation using three levels:

- **🔴 关键误解 (Red - Critical Misconception)**: Factual errors, inverted causality, or reciting jargon without grasping the underlying mechanism.
- **🟡 理解不完整 (Yellow - Missing Link)**: The core intuition is right, but an important condition, boundary, or step was skipped.
- **🟢 表述已过关 (Green - Solid)**: Accurate intuition expressed in their own words. Optionally offer a sharper phrasing or a real-world edge case to deepen it.

**Diagnostic Rules:**

- Never just give a generic "讲得很好" / "Great job". Quote the specific part of their explanation that is strong or shaky.
- If there are any **🔴 Red** items (or a critical missing link), do not move to the next node yet. Give a targeted hint or ask one probing question ("那如果遇到 X 情况，按你刚才的说法会发生什么？") so they can fix the gap themselves.
- **Auto-Advance on Clearance**: Once all **🔴 Red** items are cleared and any key probing question is resolved, do **NOT** pause to ask whether the user wants to pull the next node. Automatically complete Stage 3 sync/summary and roll straight into Stage 1 of the next node in the Node Map in the same turn (unless it was the last node of the chapter or the user asks to pause).

### 3. Stage 3: Node Takeaway, Cold-Start Card & Dual-End Sync

When a node is cleared (or at the end of the study session), output a compact summary / sync confirmation and record:

- **已掌握核心 (Mastered)**: 1 to 3 plain-language takeaways with their formal terms attached.
- **有效比喻 (Anchor Metaphor)**: The metaphor that clicked best, plus its failure boundary.
- **曾踩过的坑 (Cleared Red Flags)**: Any 🔴 misconceptions or 🟡 gaps caught and fixed during the session.
- **隔天冷启动盲区题 (Cold-Start Prompts)**: Convert the user's **real follow-up questions** from Stage 1 and any **🔴 Red** items from Stage 2 into 1 to 3 standalone, context-free questions (with zero hints baked in) so the user can paste them into a fresh chat 24 to 72 hours later to test true recall.

**Dual Cloud + Local Sync & Multi-Track Separation:**
- Whenever a node is cleared, sync the progress and Stage 3 Cold-Start Card to **both**:
  1. **Cloud Spreadsheet (e.g., Google Sheets)**: Maintain 3 tabs — `学习进度看板` (Progress Dashboard), `冷启动盲区卡片` (Cold-Start Review Cards), and `课件教材库` (Courseware Library). Always tag every row with its **`学习专题` (Study Track)** so multiple parallel study tracks stay cleanly separated in the same ledger.
  2. **Local Review Log**: Append the Stage 3 card and check off progress in the user's local Markdown review log file (`99_COLD_START_REVIEW_LOG.md`) when their computer is online.
- **Offline Fallback**: If the local computer is offline or unreachable, write to the cloud spreadsheet only and mark `本地同步状态` as `待本地上线补写` (Pending Local Backfill) so pending entries can be synced once the computer reconnects.

## Gotchas

- **Never compress a whole deck into one vague essay**: Long explanations hit shallow summary traps and destroy comprehension. Always start with the Node Map and teach one node at a time.
- **Never skip straight to Socratic grilling from zero**: On unfamiliar topics, always lay down the plain-language mechanism and metaphor before quizzing.
- **Do not lecture like a textbook**: If your Stage 1 response starts with "X is defined as..." followed by abstract nouns, rewrite it from the concrete action outward.
- **Do not over-police minor wording**: In Stage 2, distinguish between a true conceptual error (🔴) and a casual wording choice (🟢). Reward genuine intuition in plain language.
- **Respect the user's pacing**: If the user says "这个我懂了，直接下一节" or "skip quiz", immediately adapt without insisting on the quiz.
