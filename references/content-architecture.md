# README Content Architecture

A great GitHub README is an adoption funnel, not an internal wiki. Keep searchable text and copyable commands in Markdown; use SVG only where visual hierarchy or architecture communicates faster than prose.

## 1. Core 6-Section Reading Order (Every Repo)

| # | Section | Goal | Length Budget |
| :---: | :--- | :--- | :--- |
| **1** | **Hero Banner** | Identify name + plain-language value + visual proof motif in 3 seconds | 1 full-width `assets/readme/hero.svg` (`width="100%"`) |
| **2** | **Value Hook** | State what problem it solves and what it outputs without jargon | 1–2 sentences |
| **3** | **Capabilities / Modes** | Show how it works or what modes/options exist | 1 compact table or 4–6 bullets |
| **4** | **Real Proof / Examples** | Show real outputs, before/after contrast, or live screenshots | 2–6 images in 2-col (`49%`) or 3-col (`32%`) centered grid |
| **5** | **Install & Quickstart** | Shortest path from zero to first successful run | Agent install / CLI command + 2–3 copyable examples |
| **6** | **Boundaries & License** | Dependencies, known limits, privacy guarantees, and license | 1 short paragraph + license link |

---

## 2. Optional Open-Source Modules (Add When Relevant)

For public tools, CLI apps, desktop apps, and libraries, selectively plug in these proven modules (skip any module that adds noise to a small repo):

### 2.1 i18n Language Switcher (Multi-language Repos)
Place directly above the Hero Banner when maintaining `README.md` + `README.zh-CN.md` (or `README.zh.md`) + `README.ja.md`:

```html
<p align="right">
  <strong>English</strong> · <a href="./README.zh-CN.md">简体中文</a> · <a href="./README.ja.md">日本語</a>
</p>
```
- Keep all language READMEs structurally aligned and pointing to valid local image paths.
- Use language-neutral or bilingual diagrams where possible; split into `assets/readme/en/` and `assets/readme/zh/` only when hero copy must be localized.

### 2.2 Status Badges (Max 3–4 Real Badges)
Place centered below the Hero or title using `style=flat-square`. Only include verifiable metadata (runtime version, npm/PyPI package, CI status, License)—never vanity or fabricated badges:

```markdown
[![Node.js](https://img.shields.io/badge/node-%3E%3D22-43853d?style=flat-square)](https://nodejs.org)
[![npm](https://img.shields.io/npm/v/<pkg>?style=flat-square)](https://www.npmjs.com/package/<pkg>)
[![License](https://img.shields.io/badge/license-MIT-blue?style=flat-square)](./LICENSE)
```

### 2.3 Why This Exists (Pain-Point Contrast)
Best for tools replacing a messy manual workflow. List 3–5 concrete failure points, followed by 1 sentence stating the project's core model.

### 2.4 Command Map / Supported Targets
Best for CLIs or multi-platform tools. Use a 2-column table (`Command` | `What it does`) instead of long flag dumps. Collapse long target lists (>12 items) inside `<details>` if they push Quickstart down.

### 2.5 FAQ (3–5 Real Questions)
Best for tools that touch local state, files, or system permissions (e.g., "Where is state stored?", "Does it overwrite my files?", "How do I recover?").

### 2.6 Star History (Public GitHub Repos Only)
Place directly above `## License` once the public `<owner>/<repo>` is known. Use GitHub's `<picture>` dark/light media query so the chart matches both themes:

```html
## Star History

<a href="https://www.star-history.com/#<owner>/<repo>&Date">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=<owner>/<repo>&type=Date&theme=dark" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=<owner>/<repo>&type=Date" />
   <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=<owner>/<repo>&type=Date" />
 </picture>
</a>
```

### 2.7 Development & Platform Notes
For open-source apps/libraries, keep local build/test commands and OS-specific install notes (e.g., macOS Gatekeeper quarantine notes) near the bottom, or fold lengthy details into `<details>` / `docs/`.

---

## 3. Multi-Column Image Grid Patterns (GitHub-Safe)

Always use `<p align="center">` with repository-relative paths and descriptive `alt` text:

```html
<!-- Full-width hero or workflow -->
<p align="center">
  <img src="./assets/readme/hero.svg" width="100%" alt="项目名：一句话核心价值">
</p>

<!-- 2-column comparison or showcase -->
<p align="center">
  <img src="./examples/case-1.svg" width="49%" alt="示例 1 说明">
  <img src="./examples/case-2.svg" width="49%" alt="示例 2 说明">
</p>

<!-- 3-column showcase -->
<p align="center">
  <img src="./examples/a.svg" width="32%" alt="示例 A">
  <img src="./examples/b.svg" width="32%" alt="示例 B">
  <img src="./examples/c.svg" width="32%" alt="示例 C">
</p>
```

## 4. Copy Deletion Rules

Cut or move out of the opening screen:
- Repeated marketing adjectives ("revolutionary", "next-generation", "powerful", "seamless").
- Full directory trees before the reader knows what the project does.
- Changelogs, contributor lists, and deep configuration matrices (move to `docs/` or collapse in `<details>`).
- Unverified claims (never fabricate star counts, speedups, or compatibility matrices).
