#!/usr/bin/env python3
"""Zero-dependency deterministic auditor for GitHub READMEs and SVG assets."""

from __future__ import annotations

import os
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

PERSONAL_PATH_RE = re.compile(r"(/Users/[A-Za-z0-9._-]+/|/home/[A-Za-z0-9._-]+/|C:\\\\Users\\\\[A-Za-z0-9._-]+\\\\)")
MD_IMG_RE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")
HTML_IMG_RE = re.compile(r"<img\b([^>]+)>", re.IGNORECASE)
MD_LINK_RE = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)]+)\)")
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

    if 'fill="#FFFFFF"' not in content and "fill='#FFFFFF'" not in content and 'fill="#fff"' not in content.lower():
        warnings.append(f"SVG may lack explicit opaque #FFFFFF background for GitHub Dark Mode ({svg_path.name})")

    size_kb = svg_path.stat().st_size / 1024
    if size_kb > 100:
        errors.append(f"SVG exceeds 100 KB ({svg_path.name}: {size_kb:.1f} KB)")
    elif size_kb > 50:
        warnings.append(f"SVG is larger than 50 KB ({svg_path.name}: {size_kb:.1f} KB)")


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

    # 1. Check leaked personal paths (outside fenced code blocks check is too loose; check whole file)
    for m in PERSONAL_PATH_RE.finditer(text):
        errors.append(f"Leaked personal absolute path in README: {m.group(0)}")

    # 2. Collect and validate images
    local_svgs: set[Path] = set()
    img_count = 0

    for alt, raw_src in MD_IMG_RE.findall(text):
        img_count += 1
        if not alt.strip():
            errors.append(f"Markdown image missing alt text: {raw_src}")
        src = clean_target(raw_src)
        if not is_external(src):
            resolved = (base_dir / src).resolve()
            if not resolved.is_file():
                errors.append(f"Missing local image: {src}")
            elif resolved.suffix.lower() == ".svg":
                local_svgs.add(resolved)

    for attrs in HTML_IMG_RE.findall(text):
        img_count += 1
        src_m = re.search(r'\bsrc\s*=\s*["\']([^"\']+)["\']', attrs, re.IGNORECASE)
        alt_m = re.search(r'\balt\s*=\s*["\']([^"\']*)["\']', attrs, re.IGNORECASE)
        if not alt_m or not alt_m.group(1).strip():
            errors.append(f"HTML <img> missing non-empty alt text: {src_m.group(1) if src_m else attrs[:40]}")
        if src_m:
            src = clean_target(src_m.group(1))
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
        warnings.append("README contains no images (consider adding a hero or proof diagram)")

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
