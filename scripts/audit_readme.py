#!/usr/bin/env python3
"""Zero-dependency deterministic auditor for GitHub READMEs and SVG assets."""

from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

PERSONAL_PATH_RE = re.compile(
    r"(/Users/[A-Za-z0-9._-]+/|/home/[A-Za-z0-9._-]+/|C:\\\\Users\\\\[A-Za-z0-9._-]+\\\\)"
)
MD_IMG_RE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")
HTML_IMG_RE = re.compile(r"<img\b([^>]+)>", re.IGNORECASE)
MD_LINK_RE = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)]+)\)")
H2_RE = re.compile(r"^##\s+(.+?)\s*$", re.MULTILINE)
ARCH_HEADING_RE = re.compile(r"(architecture|system design|internal|架构|系统设计)", re.IGNORECASE)
USER_SECTION_RE = re.compile(
    r"(feature|showcase|preview|demo|overview|quick\s*start|usage|example|gallery|"
    r"核心功能|功能特性|界面预览|效果预览|核心能力|快速开始|使用示例)",
    re.IGNORECASE,
)
FEATURE_SECTION_RE = re.compile(
    r"(feature|showcase|preview|demo|overview|example|gallery|blueprint|capabilit|"
    r"核心功能|功能特性|界面预览|效果预览|核心能力|使用示例|布局原型)",
    re.IGNORECASE,
)
GUI_HINT_RE = re.compile(
    r"\b(desktop app|web app|mobile app|macos app|ios app|electron|tauri|swiftui|dashboard|workbench)\b|"
    r"(桌面应用|桌面端|网页控制台|客户端界面)",
    re.IGNORECASE,
)
RASTER_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".avif"}
FORBIDDEN_SVG_PATTERNS = [
    (re.compile(r"<script\b", re.IGNORECASE), "contains forbidden <script> tag"),
    (re.compile(r"<foreignObject\b", re.IGNORECASE), "contains forbidden <foreignObject> tag"),
    (re.compile(r"@import\b", re.IGNORECASE), "contains forbidden @import remote font rule"),
    (re.compile(r"\bon(?:load|click|error|mouseover)\s*=", re.IGNORECASE), "contains forbidden inline event handler"),
]


def is_external(target: str) -> bool:
    return target.startswith(("http://", "https://", "mailto:", "#", "data:"))


def clean_target(raw: str) -> str:
    target = raw.strip().split()[0]
    target = target.split("#", 1)[0].split("?", 1)[0]
    return target


def has_opaque_canvas(content: str) -> bool:
    lowered = content.lower()
    if 'fill="#ffffff"' in lowered or "fill='#ffffff'" in lowered or 'fill="#fff"' in lowered or "fill='#fff'" in lowered:
        return True
    if "--canvas" in lowered and ('fill="var(--canvas)"' in lowered or "fill='var(--canvas)'" in lowered or "fill: var(--canvas)" in lowered):
        return True
    return False


def audit_svg(svg_path: Path, errors: list[str], warnings: list[str]) -> None:
    try:
        content = svg_path.read_text(encoding="utf-8")
    except Exception as exc:
        errors.append(f"SVG unreadable ({svg_path.name}): {exc}")
        return

    try:
        root = ET.fromstring(content)
    except ET.ParseError as exc:
        errors.append(f"SVG invalid XML ({svg_path.name}): {exc}")
        return

    if not root.attrib.get("viewBox"):
        errors.append(f"SVG missing viewBox ({svg_path.name})")

    for pattern, reason in FORBIDDEN_SVG_PATTERNS:
        if pattern.search(content):
            errors.append(f"SVG {reason} ({svg_path.name})")

    if PERSONAL_PATH_RE.search(content):
        errors.append(f"SVG leaks personal absolute path ({svg_path.name})")

    if not has_opaque_canvas(content):
        warnings.append(
            f"SVG may lack explicit opaque background (--canvas or #FFFFFF) for GitHub Dark Mode ({svg_path.name})"
        )

    size_kb = svg_path.stat().st_size / 1024
    if size_kb > 100:
        errors.append(f"SVG exceeds 100 KB ({svg_path.name}: {size_kb:.1f} KB)")
    elif size_kb > 50:
        warnings.append(f"SVG is larger than 50 KB ({svg_path.name}: {size_kb:.1f} KB)")


def audit_user_first_structure(
    text: str,
    image_positions: list[tuple[int, str]],
    warnings: list[str],
    is_skill_repo: bool = False,
) -> None:
    headings = [(m.start(), m.group(1).strip()) for m in H2_RE.finditer(text)]
    if not headings:
        return

    first_user_pos = next((pos for pos, title in headings if USER_SECTION_RE.search(title)), None)
    first_arch_heading_pos = next((pos for pos, title in headings if ARCH_HEADING_RE.search(title)), None)
    first_arch_img_pos = next(
        (pos for pos, src in image_positions if re.search(r"arch(?:itecture)?[^/]*\.svg$", src, re.IGNORECASE)),
        None,
    )

    if first_user_pos is not None:
        if first_arch_heading_pos is not None and first_arch_heading_pos < first_user_pos:
            warnings.append(
                "Architecture heading appears before Features/Quick Start — move user value & real proof above architecture"
            )
        if first_arch_img_pos is not None and first_arch_img_pos < first_user_pos:
            warnings.append(
                "Architecture diagram appears above the fold before Features/Quick Start — lead with real product proof instead"
            )

    if not any(FEATURE_SECTION_RE.search(title) for _pos, title in headings):
        warnings.append(
            "No Features/Showcase section found — add concrete user-facing capabilities so visitors know what the project does"
        )

    has_raster_screenshot = any(Path(src).suffix.lower() in RASTER_EXTS for _pos, src in image_positions)
    if not is_skill_repo and GUI_HINT_RE.search(text) and not has_raster_screenshot:
        warnings.append(
            "GUI/app keywords detected without any real UI screenshot (.png/.webp/.gif) — embed real product screenshots instead of relying only on SVGs"
        )


def audit_readme(readme_path: Path) -> int:
    errors: list[str] = []
    warnings: list[str] = []

    if not readme_path.is_file():
        print(f"ERROR: README not found: {readme_path}", file=sys.stderr)
        return 1

    base_dir = readme_path.parent
    text = readme_path.read_text(encoding="utf-8")

    if not text.strip():
        errors.append("README is empty")

    # 1. Check leaked personal paths
    for m in PERSONAL_PATH_RE.finditer(text):
        errors.append(f"Leaked personal absolute path in README: {m.group(0)}")

    # 2. Collect and validate images
    local_svgs: set[Path] = set()
    image_positions: list[tuple[int, str]] = []
    img_count = 0

    for m in MD_IMG_RE.finditer(text):
        alt, raw_src = m.group(1), m.group(2)
        img_count += 1
        if not alt.strip():
            errors.append(f"Markdown image missing alt text: {raw_src}")
        src = clean_target(raw_src)
        image_positions.append((m.start(), src))
        if not is_external(src):
            resolved = (base_dir / src).resolve()
            if not resolved.is_file():
                errors.append(f"Missing local image: {src}")
            elif resolved.suffix.lower() == ".svg":
                local_svgs.add(resolved)

    for m in HTML_IMG_RE.finditer(text):
        attrs = m.group(1)
        img_count += 1
        src_m = re.search(r'\bsrc\s*=\s*["\']([^"\']+)["\']', attrs, re.IGNORECASE)
        alt_m = re.search(r'\balt\s*=\s*["\']([^"\']*)["\']', attrs, re.IGNORECASE)
        if not alt_m or not alt_m.group(1).strip():
            errors.append(f"HTML <img> missing non-empty alt text: {src_m.group(1) if src_m else attrs[:40]}")
        if src_m:
            src = clean_target(src_m.group(1))
            image_positions.append((m.start(), src))
            if not is_external(src):
                resolved = (base_dir / src).resolve()
                if not resolved.is_file():
                    errors.append(f"Missing local image: {src}")
                elif resolved.suffix.lower() == ".svg":
                    local_svgs.add(resolved)

    # 3. Validate relative Markdown links
    for _label, raw_href in MD_LINK_RE.findall(text):
        href = clean_target(raw_href)
        if href and not is_external(href):
            resolved = (base_dir / href).resolve()
            if not resolved.exists():
                errors.append(f"Broken relative link: {href}")

    # 4. Audit all referenced local SVGs
    for svg_path in sorted(local_svgs):
        audit_svg(svg_path, errors, warnings)

    if img_count == 0:
        warnings.append("README contains no images (consider adding a hero or real visual proof)")

    # 5. Audit user-first README structure
    is_skill_repo = (base_dir / "SKILL.md").is_file()
    audit_user_first_structure(text, image_positions, warnings, is_skill_repo=is_skill_repo)

    print(f"Audited: {readme_path}")
    print(f"Images checked: {img_count} (local SVGs: {len(local_svgs)})")
    if warnings:
        print(f"\nWarnings ({len(warnings)}):")
        for w in warnings:
            print(f"  - {w}")
    if errors:
        print(f"\nErrors ({len(errors)}):")
        for e in errors:
            print(f"  - {e}")
        return 1

    print("\nPASS: 0 errors.")
    return 0


def main() -> int:
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print("Usage: python3 scripts/audit_readme.py <path/to/README.md> [more READMEs...]")
        return 0 if len(sys.argv) == 2 else 1
    exit_code = 0
    for arg in sys.argv[1:]:
        code = audit_readme(Path(arg).resolve())
        if code != 0:
            exit_code = code
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
