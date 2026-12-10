# GitHub-Safe SVG & Media Rules

GitHub sanitizes SVGs aggressively when rendering `README.md` inside `<img>` tags. Follow these guardrails so every asset renders cleanly on desktop, mobile, Light Mode, and Dark Mode.

## 1. Forbidden SVG Features
- **No `<script>` or inline event handlers** (`onload`, `onclick`, `onerror`) — stripped by GitHub.
- **No `<foreignObject>`** — unreliable and stripped in many Markdown viewers.
- **No `@import` or remote web fonts** — blocked by GitHub CSP; rely on system font stacks defined in `$vint-draw`.
- **No external `<image href="https://...">` or relative raster links inside SVG** — broken across renderers; keep SVGs 100% self-contained pure vector.
- **No `--` inside XML comments** — breaks strict XML parsing; always escape `&` as `&amp;` in text nodes.

## 2. Dark Mode Canvas Safety
- Always draw an explicit opaque background `<rect>` as the first rendered element inside the SVG:
  - **Preferred (`$vint-draw` v3)**: define `--canvas: #FFFFFF` in `:root` (with `@media (prefers-color-scheme: dark)` override) and render `<rect ... fill="var(--canvas)" .../>`.
  - **Static fallback**: explicit `fill="#FFFFFF"` with a subtle hairline border.
- Never rely on a transparent SVG background with dark ink text—dark text disappears on GitHub Dark Mode.

## 3. Sizing & Legibility
- Standard README `viewBox` width: **`960`** (embedded with `<img src="./assets/readme/..." width="100%" alt="...">`).
- Keep body/label text readable at GitHub's ~900px desktop content width (`≥ 12px` for body/captions, `≥ 11px` for secondary tags) and verify zero text overlap or clipping via `$vint-draw`'s `verify-svg.mjs --strict`.

## 4. File Hygiene
- Keep individual SVGs under **50 KB** (hard limit **100 KB**).
- Keep UI screenshots crisp and reasonably sized (prefer `.png` / `.webp` under ~1 MB; trim empty desktop margins).
- Store README visuals in `assets/readme/`; store real skill/tool sample outputs in `examples/`.
- Always use repository-relative paths (`./assets/readme/...`) and descriptive, non-empty `alt` attributes.
