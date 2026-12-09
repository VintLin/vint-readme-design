# GitHub-Safe SVG Production Rules

GitHub sanitizes SVGs aggressively when rendering `README.md`. Follow these hard rules so every asset renders identically across desktop, mobile, Light Mode, and Dark Mode.

## 1. Forbidden SVG Features
- **No `<script>` or event handlers** (`onload`, `onclick`) — stripped by GitHub.
- **No `<foreignObject>`** — unreliable and stripped in many Markdown viewers.
- **No `@import` or remote web fonts** — blocked by GitHub CSP; use CJK-first system fonts only.
- **No essential SMIL/CSS animations** — GitHub renders SVGs inside `<img>` tags where animations are restricted or distracting; keep SVGs crisp and static.
- **No external `<image href="https://...">` or relative raster links inside SVG** — broken across renderers. Keep SVGs 100% pure vector.

## 2. Sizing & Legibility
- Standard `viewBox` width: **`960`** (or `920` for compact strips), embedded with `<img src="./assets/readme/..." width="100%">`.
- At GitHub's ~900px desktop content width, keep:
  - Titles: `26–34px`
  - Node headings: `14.5–18px`
  - Body / subtitles: `12.5–15px` (never smaller than `11.5px` for readable labels)
- Estimate text width safely (`CJK ≈ font-size × 1.05`, `Latin/digits ≈ font-size × 0.6`) and leave `≥ 14px` horizontal padding inside every pill and card.

## 3. Dark Mode Safety
- Always draw an explicit opaque background `<rect x="0.5" y="0.5" width="..." height="..." rx="14" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>` as the first element.
- Never rely on transparent backgrounds with dark `#0F172A` text—transparent dark text becomes invisible on GitHub Dark Mode.

## 4. File Hygiene
- Keep individual SVGs under **50 KB** (typically 3–12 KB for clean vector diagrams).
- Always validate XML well-formedness (`xml.etree.ElementTree.parse`) before delivery.
- Store README-only visuals in `assets/readme/`; store real task outputs in `examples/`.
