<p align="right">
  <strong>English</strong> · <a href="./README.zh-CN.md">简体中文</a>
</p>

<p align="center">
  <img src="./assets/readme/hero.svg" width="100%" alt="vint-readme-design: user-first GitHub READMEs that lead with real product proof before architecture">
</p>

<p align="center">
  <a href="./SKILL.md"><img src="https://img.shields.io/badge/Agent_Skill-vint--readme--design-2563EB?style=flat-square" alt="Agent Skill vint-readme-design"></a>
  <img src="https://img.shields.io/badge/python-%3E%3D3.10-16A34A?style=flat-square" alt="Python 3.10+">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-0F172A?style=flat-square" alt="MIT License"></a>
</p>

Turn architecture-heavy GitHub READMEs into **user-first adoption funnels**—leading with what the project does, real product proof (UI screenshots, CLI outputs, or output galleries), and plain-language features before internal diagrams—backed by a zero-dependency Python auditor.

## Showcase

<p align="center">
  <img src="./assets/readme/before-after.svg" width="100%" alt="Before and after comparison: from internal jargon to user-first hierarchy, real proof, and automated auditing">
</p>

<p align="center">
  <img src="./assets/readme/workflow.svg" width="100%" alt="Four-step workflow: classify repo and extract user brief, build adoption funnel, pair real proof with vint-draw SVGs, run deterministic audit">
</p>

## Features

- **User-First Adoption Funnel**: Replaces developer-internal memos (`schema v1`, `protocol v4`, module dumps) with clear reading order: *What it does → Real Proof → Features → Quick Start → Optional Architecture*.
- **Repo-Type Branching**: Adapts primary visual proof to the project type—real UI screenshots/GIFs for **GUI Apps**, real terminal output for **CLIs**, clickable output galleries for **Agent Skills**, and 5-line snippets for **Libraries**.
- **Screenshot-vs-SVG Guardrail**: Never substitutes an architecture diagram for missing UI screenshots; delegates Hero banners and conceptual SVGs to [`$vint-draw`](https://github.com/VintLin/vint-draw) as the single source of truth.
- **Deterministic Local Auditor**: Zero-dependency Python 3 script verifies links, local assets, `alt` attributes, SVG dark-mode canvas safety, privacy leaks, and user-first section ordering.

| Mode | What It Changes | Untouched by Default |
| :--- | :--- | :--- |
| **README mode** | Applies the user-first bilingual funnel (`README.md` + `README.zh-CN.md`), real proof placement, badges, Star History, and `assets/readme/*` | Never commits, pushes, or opens PRs without approval |
| **Asset-only mode** | Plans and produces only the requested README assets under `assets/readme/` | Leaves `README.md` copy and links unchanged |
| **Audit mode** | Reports user-first ordering issues, missing UI screenshots, broken links, missing `alt`, SVG safety, and leaked paths | Read-only—modifies zero files |

## Quick Start

Install via CLI or send `https://github.com/VintLin/vint-readme-design` directly to your coding agent:

```bash
npx skills add VintLin/vint-readme-design
```

Usage prompts:

```text
Use $vint-readme-design to redesign this repository's README around user-facing features and real UI/output proof, then audit it locally.
```

```text
Use $vint-readme-design in asset-only mode to draw a Hero SVG (via $vint-draw) without editing README.md.
```

```text
Use $vint-readme-design to run a read-only audit of README.md and README.zh-CN.md.
```

## Architecture & Docs

- Delegates all SVG visual tokens, light/dark CSS variables (`--canvas`, `--ink`, `--accent`), typography, and strict Chrome verification (`verify-svg.mjs --strict`) to [`vint-draw`](https://github.com/VintLin/vint-draw).
- Zero external dependencies; `python3 scripts/audit_readme.py README.md [README.zh-CN.md ...]` uses Python 3.10+ standard library only.
- Never fabricates stars, benchmarks, or testimonials; blocks leaked personal absolute paths and credentials.
- References: [`SKILL.md`](./SKILL.md) · [`references/content-architecture.md`](./references/content-architecture.md) · [`references/visual-system.md`](./references/visual-system.md) · [`references/github-svg-rules.md`](./references/github-svg-rules.md).

## Star History

<a href="https://www.star-history.com/#VintLin/vint-readme-design&Date">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=VintLin/vint-readme-design&type=Date&theme=dark" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=VintLin/vint-readme-design&type=Date" />
   <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=VintLin/vint-readme-design&type=Date" />
 </picture>
</a>

## License

[MIT](./LICENSE)
