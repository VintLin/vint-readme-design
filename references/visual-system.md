# Visual Asset Policy & `$vint-draw` Delegation

`vint-readme-design` separates **real product proof** from **conceptual SVG illustration**, and delegates all SVG visual styling to **`$vint-draw`** as the single source of truth.

---

## 1. Screenshot vs. SVG Decision Rule

Choose the medium that proves the claim fastest:

| What You Want to Show | Required Asset Type | Why |
| :--- | :--- | :--- |
| **App interface / visual UX** | **Real screenshot** (`.png` / `.webp`) or short `.gif` | Users want to see the real app, not an abstract box diagram pretending to be UI |
| **CLI command & output** | **Markdown code block** (or real terminal screenshot) | Copyable, searchable, zero maintenance drift |
| **Repo Hero banner** | **`$vint-draw` Hero SVG** (`assets/readme/hero.svg`, `960 × 320–360`) | Gives the repository a clean, unified identity with crisp vector text |
| **Before/After, workflow, or concept** | **`$vint-draw` SVG** (`assets/readme/*.svg`) | Communicates mental models faster than prose—use sparingly (max 1–2 per README) |
| **System architecture** | **`$vint-draw` SVG** placed in `## Architecture & Docs` | Helpful for contributors, never a replacement for Showcase or Features |

---

## 2. Single Source of Truth: `$vint-draw`

Do **not** maintain separate color hexes, font stacks, stroke weights, or dark-mode rules inside `vint-readme-design`. Whenever you create or update a README SVG (`hero.svg`, `workflow.svg`, `before-after.svg`, `architecture.svg`):

1. **Follow `$vint-draw`** for all visual tokens, typography, light-first + dark-mode CSS variables (`--canvas`, `--ink`, `--ink-muted`, `--accent`), hand-drawn `.ds-marker` highlights, and layout blueprints (`01`–`16`).
2. **Hero Banner composition (`960 × 320–360`)**:
   - **Left column (~55%)**: concise category eyebrow/pill, project title, 1–2 short plain-language lines of user value, and 2–3 key feature chips or install preview.
   - **Right column (~42%)**: a project-native visual motif (mini UI card, terminal snippet, input→output flow, or isometric schematic) in `$vint-draw` style.
3. **Verify every SVG** with `$vint-draw`'s strict verifier before handoff:
   ```bash
   node /path/to/vint-draw/scripts/verify-svg.mjs --strict assets/readme/*.svg
   ```

---

## 3. Asset Budget per README

- **GUI App**: 1 Hero SVG + 1–3 real UI screenshots/GIFs (above Features) + 0–1 optional Architecture SVG (at the bottom).
- **CLI / Library**: 1 Hero SVG + real Markdown usage/output block + 0–1 workflow/before-after SVG.
- **Agent Skill**: 1 Hero SVG + real output gallery (clickable SVG/image preview table) + 0–1 workflow SVG.
