---
name: vint-readme-design
description: Redesign GitHub README homepages or produce GitHub-safe pure-SVG README visual assets (hero banners, before/after cards, workflow strips, architecture diagrams) in Vint's minimalist pure-white line-art visual system. Use when a user asks to beautify, redesign, simplify, or audit a GitHub README, or create README hero/diagram assets. Do not invent metrics, benchmarks, or private paths.
---

Turn any repository README into a calm, high-signal homepage that explains the project in 10 seconds and gets readers to their first command in 30 seconds—using Markdown for searchable text/commands and deterministic pure-white SVG for visual structure.

## Modes

Confirm or infer one execution mode before editing:
- **README mode** — restructure reading order, tighten copy, produce matching SVG assets under `assets/readme/`, and update `README.md`.
- **Asset-only mode** — create only the requested SVG assets (hero, before/after, workflow, diagram) under `assets/readme/`; leave `README.md` untouched unless embedding is explicitly requested.
- **Audit mode** — inspect an existing README for clarity, proof order, broken assets, and privacy leaks without editing files.

If the user's scope is ambiguous (e.g., "beautify this repo"), ask once whether they want **README mode**, **Asset-only mode**, or **Audit mode**.

## Workflow

Execute in order. Complete each step's exit check before moving on.

### 1. Inspect real repository facts
Read the existing `README.md`, directory tree, package metadata, real outputs/screenshots, and license. Extract a 4-line brief before writing or drawing anything:
- **Audience**: who uses this repo
- **One-sentence value**: what problem it solves in plain language
- **Primary proof**: real screenshot, output, or mechanism (never invent stars, benchmarks, or fake testimonials)
- **First action**: shortest install + first command

Exclude private material by default: personal absolute paths, credentials, raw logs, and internal-only links.

*Done when*: the 4-line brief is grounded 100% in verified repository files.

### 2. Structure the README reading order (README mode)
Follow [`references/content-architecture.md`](references/content-architecture.md). Sequence sections so proof and value appear before implementation detail:
1. **Hero Banner** (`assets/readme/hero.svg`)
2. **One-sentence value** (1–2 plain sentences)
3. **Core capabilities / modes** (compact table or 4–6 bullets)
4. **Visual proof / examples** (2-column `49%` or 3-column `32%` grid of real outputs)
5. **Install & quickstart** (Agent install + CLI install + 2–3 copyable prompts/commands)
6. **Boundaries & License**

For public apps, CLIs, and libraries, selectively plug in optional open-source modules from [`references/content-architecture.md`](references/content-architecture.md) (i18n language switcher, 3–4 real `flat-square` badges, Why This Exists, Command Map, FAQ, dark-mode-safe Star History, Development notes) only when they genuinely help readers.

*Done when*: every section has a distinct job, zero repeated slogans, and all commands remain copyable Markdown (never rasterized inside images).

### 3. Build GitHub-safe SVG assets in Vint's visual system
Consult [`references/visual-system.md`](references/visual-system.md) and [`references/github-svg-rules.md`](references/github-svg-rules.md).
- Canvas: pure white `#FFFFFF` rounded frame (`rx="14"`, `stroke="#E2E8F0"`), ensuring clean contrast on both GitHub Light and Dark themes.
- Header: top-left bold-italic title (`#0F172A`) + light-gray italic subtitle (`#94A3B8`).
- Visual grammar: solid semantic pills (`#2563EB` / `#EA580C` / `#16A34A` / `#EC4899`), pastel rounded cards, `#1E293B` geometric line-art icons (`1.6–1.7px`) with pastel spot fills, and semantic dashed arrows.
- Keep SVGs 100% self-contained: no `<script>`, no `<foreignObject>`, no external fonts, no unverified base64 bloat, and no text clipping.

*Done when*: every SVG parses as valid XML, lives in `assets/readme/` (or `examples/`), and uses only repository-relative paths.

### 4. Audit and hand off
Run the bundled deterministic auditor:

```bash
python3 scripts/audit_readme.py /path/to/repo/README.md [README.zh-CN.md ...]
```

Fix any errors (missing local assets, missing `alt` text, leaked absolute paths, forbidden SVG tags, or oversized files). Show the user what changed and do not commit, push, or open PRs without explicit approval.

*Done when*: `audit_readme.py` exits 0 with zero errors.

## Reference pointers

- [`references/content-architecture.md`](references/content-architecture.md) — **Read in Step 2.** Section sequencing, copy-cutting rules, multi-column example grids, and anti-patterns.
- [`references/visual-system.md`](references/visual-system.md) — **Read in Step 3.** Vint's pure-white visual tokens, semantic palette, hero composition formula, and alignment with `$vint-draw`.
- [`references/github-svg-rules.md`](references/github-svg-rules.md) — **Read in Step 3.** GitHub Markdown/SVG renderer constraints, dark-mode safety, typography sizing, and file-size budgets.
- [`scripts/audit_readme.py`](scripts/audit_readme.py) — **Run in Step 4.** Zero-dependency Python 3 checker for README links, local assets, `alt` attributes, SVG safety, and personal path leaks.
