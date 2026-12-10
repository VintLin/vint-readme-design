# README Content Architecture

A GitHub README is a **user-first adoption funnel**, not an internal design memo. Lead with what the user gets and real proof of the product in action; push internal architecture and module boundaries below Quick Start or into `docs/`.

---

## 1. Unified Bilingual Adoption Funnel (Default)

Default to **bilingual (`README.md` English + `README.zh-CN.md` 简体中文)** with identical section order:

| # | Section (EN / ZH) | Job in the Funnel |
| :---: | :--- | :--- |
| **1** | **i18n Switcher** | Top-right `English · 简体中文` link |
| **2** | **Hero + Badges** | Full-width `assets/readme/hero.svg` + 3–4 verifiable `flat-square` badges |
| **3** | **Value Hook** | 1–2 plain-language sentences: what it does and for whom |
| **4** | **Real Proof (`## Showcase` / `## 界面预览`)** | Primary proof matched to repo type (see Section 2) — placed **above** architecture |
| **5** | **`## Features` / `## 核心功能`** | 3–5 concrete user outcomes in plain language |
| **6** | **`## Quick Start` / `## 快速开始`** | Shortest install + first copyable command or workflow |
| **7** | **`## Architecture & Docs` / `## 架构与文档`** *(optional)* | Brief system notes, optional conceptual SVG, privacy/boundaries, links to `docs/` |
| **8** | **`## Star History` & `## License` / `## 开源协议`** | Dark-mode-safe `<picture>` Star History chart + license link |

---

## 2. Repo-Type Branching Matrix (Primary Proof)

Every repo type earns trust differently. Pick the matching primary proof for Step 4 of the funnel:

| Repo Type | Primary Proof (Show First) | Feature Framing | Where Architecture Goes |
| :--- | :--- | :--- | :--- |
| **GUI App** (Web / Desktop / Mobile) | **Real UI screenshot(s)** (`.png`/`.webp`), short `.gif`, or live demo link | Daily workflows & user-visible capabilities (e.g., views, shortcuts, offline sync) | Bottom section or `docs/architecture.md` |
| **CLI Tool** | **Real terminal command + real stdout** block (or clean terminal capture) | Concrete jobs & 2-column command map (`Command` \| `What it does`) | Bottom section (only if non-obvious) |
| **Agent Skill** | **Visual output gallery / Before-After showcase** (clickable preview table or 2-col grid) | Supported tasks, trigger prompts, and quality guarantees | Bottom section (references/scripts map) |
| **Library / SDK** | **5-line copy-paste code snippet** showing input → result | Core API capabilities, ergonomics, and zero-dependency / runtime traits | Bottom section or `docs/` |

### Missing Screenshot Rule for GUI Apps
When redesigning a **GUI App** that has no screenshots in the repository:
1. Check if screenshots already exist in `docs/`, `assets/`, `public/`, or recent PRs.
2. If the app can be launched locally without destructive side effects, capture a clean screenshot into `assets/readme/` (e.g., `preview-light.png` / `preview-dark.png`).
3. If it cannot be captured automatically, **do not replace it with an architecture SVG**. Insert a clear placeholder comment or explicitly ask the user to drop 1–2 real screenshots into `assets/readme/` so the UI is visible above the fold.

---

## 3. Jargon → User-Value Copy Rewrites

Write for someone deciding in 10 seconds whether to install the project—not for someone already debugging its codebase.

| Avoid (Internal Engineering Memo) | Prefer (User-First Value) |
| :--- | :--- |
| "Local-first architecture with SQLite physical schema v1, Sync protocol v4, Better Auth BFF, and CLI envelope v2." | "A fast desktop task & calendar app that works offline first, syncs across your devices, and includes a scriptable CLI." |
| "Four-stage deterministic pipeline with AST token normalization and headless verification." | "Turns plain text descriptions into crisp, dark-mode-safe SVG diagrams with automatic overlap checks." |
| `## Overview` listing internal packages (`apps/web`, `packages/core`, `services/bff`) | `## Features` listing user outcomes (e.g., **Timeline & Calendar**, **Instant Search**, **Offline Sync**, **CLI Automation**), with repo layout moved to `## Architecture & Docs` |

---

## 4. Visual Layout Patterns (GitHub-Safe)

Always use `<p align="center">`, repository-relative paths, and descriptive `alt` text.

### Single Hero or Full-Width Screenshot
```html
<p align="center">
  <img src="./assets/readme/preview.png" width="100%" alt="App main workspace showing daily timeline and task inbox">
</p>
```

### Light / Dark Theme Screenshots (`<picture>`)
```html
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/preview-dark.png" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/preview-light.png" />
    <img src="./assets/readme/preview-light.png" width="100%" alt="App workspace preview">
  </picture>
</p>
```

### 2-Column or 3-Column Showcase Grid
```html
<p align="center">
  <img src="./assets/readme/view-1.png" width="49%" alt="Calendar view">
  <img src="./assets/readme/view-2.png" width="49%" alt="Command palette">
</p>
```

---

## 5. Optional Standard Modules

### i18n Switcher
```html
<p align="right">
  <strong>English</strong> · <a href="./README.zh-CN.md">简体中文</a>
</p>
```

### Verifiable Badges (Max 3–4, `style=flat-square`)
Only include verifiable metadata (runtime version, package registry, CI status, License).
```markdown
[![Node.js](https://img.shields.io/badge/node-%3E%3D22-43853d?style=flat-square)](https://nodejs.org)
[![License](https://img.shields.io/badge/license-MIT-0F172A?style=flat-square)](./LICENSE)
```

### Star History (Directly above `## License`)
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

### FAQ / Development Notes
Keep FAQ (3–5 real questions about data storage, privacy, or recovery) and local dev/build instructions near the bottom or inside `<details>` so Quick Start stays effortless.

---

## 6. Copy Tightening Rules

Keep out of the opening screen:
- Empty hype adjectives ("revolutionary", "next-generation", "seamless", "powerful").
- Full directory trees, database schemas, and protocol version tables before the reader knows what the app does.
- Changelogs, contributor walls, and exhaustive flag dumps (move to `docs/` or `<details>`).
- Unverified claims (never invent star counts, benchmarks, or compatibility matrices).
