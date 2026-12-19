"""Render every design-md/<brand>/preview/*.html to a PNG next to it.

screen.html renders at a 390 x 844 phone viewport and desktop.html at 1280 x 800.

Usage:
    pip install playwright && playwright install chromium
    python scripts/render_previews.py [--font-dir DIR] [brand ...]

--font-dir points at a node_modules folder that contains the free fonts used by
the previews (npm i pretendard @fontsource/line-seed-tw @fontsource/line-seed-jp @fontsource/inter @fontsource/plus-jakarta-sans
@fontsource/figtree @fontsource/source-serif-4 @fontsource/open-sauce-one).
Without it, the system fonts are used.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
VIEWPORTS = {"screen": {"width": 390, "height": 844}, "desktop": {"width": 1280, "height": 800}}


def font_css(font_dir: Path) -> str:
    """Build @font-face rules for the free fonts found under font_dir."""
    rules = []
    pretendard = font_dir / "pretendard/dist/web/static/woff2"
    for weight, name in [(400, "Regular"), (500, "Medium"), (600, "SemiBold"), (700, "Bold")]:
        f = pretendard / f"Pretendard-{name}.woff2"
        if f.exists():
            rules.append(f"@font-face{{font-family:Pretendard;font-weight:{weight};src:url('{f.as_uri()}')}}")
    fontsource = [
        ("LINE Seed TW", "line-seed-tw", "chinese-traditional"),
        ("LINE Seed JP", "line-seed-jp", "japanese"),
        ("Inter", "inter", "latin"),
        ("Plus Jakarta Sans", "plus-jakarta-sans", "latin"),
        ("Figtree", "figtree", "latin"),
        ("Source Serif 4", "source-serif-4", "latin"),
        ("Open Sauce One", "open-sauce-one", "latin"),
    ]
    for family, pkg, subset in fontsource:
        for weight in (400, 500, 600, 700, 800):
            f = font_dir / f"@fontsource/{pkg}/files/{pkg}-{subset}-{weight}-normal.woff2"
            if f.exists():
                rules.append(f"@font-face{{font-family:'{family}';font-weight:{weight};src:url('{f.as_uri()}')}}")
    return "\n".join(rules)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--font-dir", type=Path)
    parser.add_argument("brands", nargs="*")
    args = parser.parse_args()

    css = font_css(args.font_dir) if args.font_dir else ""
    pages = sorted(ROOT.glob("design-md/*/preview/*.html"))
    if args.brands:
        pages = [p for p in pages if p.parts[-3] in args.brands]

    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for html in pages:
            page = browser.new_page(viewport=VIEWPORTS.get(html.stem, VIEWPORTS["screen"]), device_scale_factor=2)
            page.goto(html.as_uri())
            if css:
                page.add_style_tag(content=css)
            page.evaluate("document.fonts.ready")
            page.wait_for_timeout(300)
            out = html.with_suffix(".png")
            page.screenshot(path=str(out))
            print(f"rendered {out.relative_to(ROOT)}")
            page.close()
        browser.close()


if __name__ == "__main__":
    main()
