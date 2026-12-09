<p align="right">
  <strong>English</strong> · <a href="./README.zh-CN.md">简体中文</a>
</p>

<p align="center">
  <img src="./assets/readme/hero.svg" width="100%" alt="vint-readme-design: minimalist pure-white SVG and crisp Markdown for high-signal GitHub READMEs">
</p>

<p align="center">
  <a href="./SKILL.md"><img src="https://img.shields.io/badge/Agent_Skill-vint--readme--design-2563EB?style=flat-square" alt="Agent Skill vint-readme-design"></a>
  <img src="https://img.shields.io/badge/python-%3E%3D3.10-16A34A?style=flat-square" alt="Python 3.10+">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-0F172A?style=flat-square" alt="MIT License"></a>
</p>

Turn cluttered GitHub READMEs into calm, high-signal engineering homepages—or generate pure-white, dark-mode-safe SVG visual assets on demand—backed by a zero-dependency Python auditor.

## Three Execution Modes

| Mode | What It Changes | Untouched by Default |
| :--- | :--- | :--- |
| **README mode** | Reading order, copy hierarchy, optional open-source modules (i18n, badges, FAQ, Star History), and `assets/readme/*.svg` | Never commits, pushes, or opens PRs without approval |
| **Asset-only mode** | Creates only the requested Hero, before/after, workflow, or architecture SVG | Leaves `README.md` copy and links unchanged |
| **Audit mode** | Reports clarity, broken links, missing `alt`, SVG safety, and leaked absolute paths | Read-only—modifies zero files |

## Visual & Workflow Examples

<p align="center">
  <img src="./assets/readme/before-after.svg" width="100%" alt="Before and after comparison: from internal jargon to value-first hierarchy, pure-white SVGs, and automated auditing">
</p>

<p align="center">
  <img src="./assets/readme/workflow.svg" width="100%" alt="Four-step workflow: inspect repo, restructure story, author pure-white SVGs, audit delivery">
</p>

Shares the exact pure-white line-art visual system with [`vint-draw`](https://github.com/VintLin/vint-draw) (`#FFFFFF` rounded canvas, `#E2E8F0` hairline frame, `#1E293B` geometric icons, and 4 semantic pastel accents) while keeping all text and commands searchable and copyable in Markdown.

## Install & Quick Start

### Install via CLI

```bash
npx skills add VintLin/vint-readme-design
```

### Install via Agent

Send `https://github.com/VintLin/vint-readme-design` to your coding agent and ask it to install this Skill.

### Usage Examples

```text
Use $vint-readme-design to redesign this repository's README around verified project facts and audit it locally before pushing.
```

```text
Use $vint-readme-design in asset-only mode to draw a pure-white Hero SVG without editing README.md.
```

```text
Use $vint-readme-design to run a read-only audit of README.md and README.zh-CN.md.
```

Full rules, optional open-source module templates, and GitHub SVG constraints live in [`SKILL.md`](./SKILL.md).

## Requirements & Boundaries

- **Requirements**: Pure Markdown/SVG authoring needs zero dependencies; running `python3 scripts/audit_readme.py README.md [README.zh-CN.md ...]` requires Python 3.10+ standard library only.
- **Boundaries**: Never fabricates stars, benchmarks, or testimonials; blocks leaked personal paths and credentials from public files; prefers real screenshots and pure vector SVGs over decorative GIFs.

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
