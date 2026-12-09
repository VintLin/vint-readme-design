# README Content Architecture

A great GitHub README is an adoption funnel, not an internal wiki. Keep searchable text and copyable commands in Markdown; use SVG only where visual hierarchy or architecture communicates faster than prose.

## 1. Standard 6-Section Reading Order

| # | Section | Goal | Length Budget |
| :---: | :--- | :--- | :--- |
| **1** | **Hero Banner** | Identify name + plain-language value + visual proof motif in 3 seconds | 1 full-width `assets/readme/hero.svg` (`width="100%"`) |
| **2** | **Value Hook** | State what problem it solves and what it outputs without jargon | 1–2 sentences |
| **3** | **Capabilities / Modes** | Show how it works or what modes/options exist | 1 compact table or 4–6 bullets |
| **4** | **Real Proof / Examples** | Show real outputs, before/after contrast, or live screenshots | 2–6 images in 2-col (`49%`) or 3-col (`32%`) centered grid |
| **5** | **Install & Quickstart** | Shortest path from zero to first successful run | Agent install + CLI command + 2–3 copyable prompts |
| **6** | **Boundaries & License** | Dependencies, known limits, privacy guarantees, and license | 1 short paragraph + license link |

## 2. Multi-Column Image Grid Patterns (GitHub-Safe)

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

## 3. Copy Deletion Rules

Cut or move out of the opening screen:
- Repeated marketing adjectives ("revolutionary", "next-generation", "powerful", "seamless").
- Full directory trees before the reader knows what the project does.
- Changelogs, contributor lists, and deep configuration matrices (move to `docs/` or collapse in `<details>`).
- Unverified claims (never fabricate star counts, speedups, or compatibility matrices).
