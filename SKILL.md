---
name: vint-readme-design
description: Redesign GitHub README homepages into user-first adoption funnels that lead with real product proof (UI screenshots, CLI output, or live examples) and plain-language features before architecture. Use when a user asks to write, redesign, simplify, or audit a GitHub README, or to decide what visual assets (real screenshots vs. `$vint-draw` SVGs) a README needs.
---

Turn any repository README into a **user-first adoption funnel** that answers three questions in 15 seconds—**what it does**, **what it looks like in action (real proof)**, and **how to try it**—before mentioning internal architecture.

## Modes

Confirm or infer one execution mode before editing:
- **README mode** — restructure reading order around user value and real proof, tighten copy, align visual assets under `assets/readme/`, and update `README.md` (+ `README.zh-CN.md`).
- **Asset-only mode** — plan and produce only the requested README visual assets under `assets/readme/`; leave `README.md` untouched unless embedding is requested.
- **Audit mode** — inspect an existing README for user-first clarity, missing real proof, broken links/assets, SVG safety, and privacy leaks without editing files.

If the scope is ambiguous (e.g., "beautify this repo"), ask once which mode the user wants.

## Workflow

Execute in order. Satisfy each step's exit check before moving on.

### 1. Classify the repo and extract a user-first brief
Inspect the existing `README.md`, directory tree, entrypoints, UI views or CLI commands, existing screenshots/demos, package metadata, and license. Produce a **5-line grounded brief** before writing or drawing:
- **Repo type**: `GUI App` (Web / Desktop / Mobile) | `CLI Tool` | `Agent Skill` | `Library / SDK`
- **Audience & plain-language value**: who uses it and what it does for them in 1–2 sentences free of internal jargon (protocol versions, schema names, BFF/envelope internals)
- **Top 3–5 user features**: concrete outcomes a user experiences, not internal modules or tables
- **Real proof inventory**: existing UI screenshots/GIFs/live URL (for GUI apps), real terminal output (for CLIs), output gallery (for skills), or 5-line snippet (for libraries). For a **GUI App** with zero screenshots in the repo, either capture a real screenshot if the app runs locally or explicitly ask the user for one—never substitute an architecture SVG as UI proof
- **First action**: shortest install/run command to reach the first result

Keep private material out of public files: personal absolute paths, credentials, raw logs, and internal-only links.

*Done when*: all 5 lines are verified from repository files, and every GUI App has either a real screenshot/demo path or an explicit user-facing note requesting one.

### 2. Build the user-first adoption funnel (README mode)
Read [`references/content-architecture.md`](references/content-architecture.md) and select the proof pattern matching the repo type. Default to **bilingual (`README.md` English + `README.zh-CN.md` 简体中文)** with identical section order unless the user requests single-language:
1. **Top-right i18n Switcher** (`English · 简体中文`)
2. **Hero Banner** (`assets/readme/hero.svg` or real product hero) + **max 3–4 verifiable `flat-square` badges**
3. **Plain-language Value Hook** (1–2 sentences answering "what is this and why care?")
4. **Real Visual Proof (`## Showcase` / `## 界面预览` or inline proof)** — real UI screenshots/GIF/demo for GUI Apps; real command + output for CLIs; output gallery for Agent Skills; 5-line usage snippet for Libraries
5. **`## Features` / `## 核心功能`** — 3–5 concrete user outcomes in plain language (feature bullets or scannable table)
6. **`## Quick Start` / `## 快速开始`** — copyable install + first command/workflow in Markdown
7. **`## Architecture & Docs` / `## 架构与文档`** *(optional, always after Quick Start)* — brief overview, optional conceptual diagram, boundaries, and links to `docs/`
8. **`## Star History`** (dark-mode-safe `<picture>` chart) & **`## License` / `## 开源协议`**

*Done when*: a first-time visitor understands what the project does and sees real proof before encountering any architecture diagram or internal terminology, and all commands remain copyable Markdown.

### 3. Choose and produce visual assets
Read [`references/visual-system.md`](references/visual-system.md) and [`references/github-svg-rules.md`](references/github-svg-rules.md).
- **Real UI / Product Proof**: use real screenshots (`.png`/`.webp`) or short `.gif` captures stored in `assets/readme/`. Use `<picture>` with `prefers-color-scheme` when both light and dark captures exist.
- **Hero Banners & Conceptual SVGs**: delegate styling, typography, light/dark tokens, and layout blueprints to **`$vint-draw`** as the single source of truth. Follow GitHub's SVG sanitizer rules (`no <script>`, `no <foreignObject>`, `no @import`, explicit opaque `--canvas` background, `< 50 KB`).

*Done when*: real product proof uses real captures/outputs, any new or edited SVG passes `$vint-draw`'s `verify-svg.mjs --strict`, and all paths are repository-relative under `assets/readme/` (or `examples/`).

### 4. Audit and hand off
Run the deterministic README auditor:

```bash
python3 scripts/audit_readme.py /path/to/repo/README.md [README.zh-CN.md ...]
```

Resolve all errors (broken links/assets, missing `alt`, leaked personal paths, forbidden SVG tags, oversized SVGs) and review any structural warnings (e.g., architecture placed before features/proof, or GUI app missing real screenshots). Summarize what changed and wait for user approval before committing, pushing, or opening PRs.

*Done when*: `audit_readme.py` exits 0 with zero errors and any remaining warnings are explicitly reported to the user.

## Reference pointers

- [`references/content-architecture.md`](references/content-architecture.md) — **Read in Step 2.** Repo-type branching matrix, user-first section sequence, screenshot showcase patterns, and jargon-to-value copy rewrites.
- [`references/visual-system.md`](references/visual-system.md) — **Read in Step 3.** Screenshot-vs-SVG decision rule and `$vint-draw` delegation contract.
- [`references/github-svg-rules.md`](references/github-svg-rules.md) — **Read in Step 3.** GitHub Markdown/SVG sanitizer constraints, dark-mode canvas safety, and file-size budgets.
- [`scripts/audit_readme.py`](scripts/audit_readme.py) — **Run in Step 4.** Zero-dependency Python 3 checker for links, assets, `alt` attributes, SVG safety, privacy leaks, and user-first structure.
