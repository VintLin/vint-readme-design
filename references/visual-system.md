# Vint README Visual System

`vint-readme-design` shares the exact same visual DNA as `$vint-draw` so every `VintLin/*` repository and blog article feels like one cohesive personal brand.

## 1. Core Visual Tokens

- **Canvas**: Pure white `#FFFFFF`, `rx="14"`, hairline border `stroke="#E2E8F0" stroke-width="1"`.
  - Why pure white with a subtle border? It blends crisply on GitHub Light Mode and stays cleanly framed with 100% text contrast on GitHub Dark Mode without maintaining dual light/dark image sets.
- **Typography**:
  - CJK-first system sans: `"PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Noto Sans SC", -apple-system, sans-serif`
  - Code/CLI mono: `"DM Mono", "SFMono-Regular", Menlo, Monaco, Consolas, monospace`
  - Top-left header: bold-italic title (`26–32px`, `font-weight: 800`, `#0F172A`) + light-gray italic subtitle (`16–18px`, `#94A3B8`).
- **Iconography**: Minimalist geometric line art (`stroke="#1E293B"`, `stroke-width="1.6–1.7"`, `round` caps/joins) with single-color pastel spot fills. No emojis, no raster clipart, no heavy drop shadows.
- **Connectors**: Slate dashed (`#1E293B`, `stroke-dasharray="6 4"`) for neutral flow; semantic dashed arrows for branches/highlights; solid `▶` for compact linear steps.

## 2. Semantic Palette

| Role | Card Fill | Stroke / Solid Pill | Heading Text |
| :--- | :--- | :--- | :--- |
| **Primary / Main Flow (Blue)** | `#EFF6FF` / `#DBEAFE` | `#3B82F6` / `#2563EB` | `#1E40AF` |
| **Action / CLI / Tool (Orange)** | `#FFF7ED` / `#FFEDD5` | `#EA580C` / `#F97316` | `#9A3412` |
| **Success / Container / Verified (Green)** | `#F0FDF4` / `#DCFCE7` | `#16A34A` / `#65A30D` | `#166534` |
| **Pain Point / Before / Warning (Pink)** | `#FDF2F8` / `#FCE7F3` | `#EC4899` / `#E11D48` | `#9D174D` |
| **Spot Fill / Accent (Cyan)** | `#E0F7FA` / `#CFFAFE` | `#06B6D4` | `#155E75` |
| **Canvas / Structure (Slate)** | `#FFFFFF` / `#F8FAFC` | `#E2E8F0` / `#1E293B` / `#CBD5E1` | `#0F172A` / `#64748B` / `#94A3B8` |

## 3. Hero Banner Composition Formula (`960 × 320`–`360`)

Build every repository Hero from real project content—never a generic gradient box:
- **Left Column (~55% width)**:
  1. Compact semantic pill tag (e.g. `AGENT SKILL · MIT` or `CLI TOOL`)
  2. Bold-italic project title (`32–36px`, `#0F172A`)
  3. 1–2 short lines of plain-language value (`15–16px`, `#475569`)
  4. 2–3 key feature chips or a copyable install preview pill (mono font)
- **Right Column (~42% width)**:
  - A **project-native geometric mini-diagram** (e.g., mini architecture card, terminal command window, file-to-SVG transform, or before/after preview) drawn in the same `#1E293B` line-art + pastel palette.

## 4. Supporting README Diagrams

- **Before / After Card (`960 × 300`)**: Left soft-pink card (`#FDF2F8`, `#EC4899`) showing the messy problem → dashed arrow → Right soft-blue/green card (`#F0FDF4`, `#16A34A`) showing the structured outcome.
- **Workflow Strip (`960 × 260`)**: 3–5 horizontal minimalist line-art icons joined by `▶` (matching `$vint-draw` blueprint `01-linear-steps`).
- **Architecture / Loop / Quadrant**: Adapt directly from `$vint-draw` blueprints `02`–`08`.
