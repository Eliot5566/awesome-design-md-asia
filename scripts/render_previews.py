"""Render every design-md/<brand>/preview/*.html to a PNG next to it.

screen.html renders at a 390 x 844 phone viewport and desktop.html at 1280 x 800.

Usage:
    pip install playwright && playwright install chromium
    python scripts/render_previews.py [--font-dir DIR] [brand ...]

--font-dir points at a node_modules folder that contains the free fonts used by
the previews (npm i pretendard @fontsource/line-seed-tw @fontsource/line-seed-jp @fontsource/inter @fontsource/plus-jakarta-sans
@fontsource/figtree @fontsource/source-serif-4 @fontsource/open-sauce-one
@fontsource/noto-sans-thai @fontsource/montserrat @fontsource/lato @fontsource/roboto).
Without it, the system fonts are used.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
VIEWPORTS = {"screen": {"width": 390, "height": 844}, "desktop": {"width": 1280, "height": 800}}


LATIN_RANGE = (
    "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,"
    "U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"
)
VIETNAMESE_RANGE = (
    "U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,"
    "U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB"
)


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
        ("Montserrat", "montserrat", "latin"),
        ("Lato", "lato", "latin"),
        ("Roboto", "roboto", "latin"),
        ("Figtree", "figtree", "latin"),
        ("Source Serif 4", "source-serif-4", "latin"),
        ("Open Sauce One", "open-sauce-one", "latin"),
        ("Noto Sans Thai", "noto-sans-thai", "thai"),
    ]
    for family, pkg, subset in fontsource:
        for weight in (400, 500, 600, 700, 800):
            f = font_dir / f"@fontsource/{pkg}/files/{pkg}-{subset}-{weight}-normal.woff2"
            if f.exists():
                rng = f";unicode-range:{LATIN_RANGE}" if family in ("Inter", "Roboto") else ""
                rules.append(f"@font-face{{font-family:'{family}';font-weight:{weight};src:url('{f.as_uri()}'){rng}}}")
    # Vietnamese letters for Inter and Roboto, so Vietnamese previews keep one typeface.
    for family, pkg in (("Inter", "inter"), ("Roboto", "roboto")):
        for weight in (400, 500, 600, 700, 800):
            f = font_dir / f"@fontsource/{pkg}/files/{pkg}-vietnamese-{weight}-normal.woff2"
            if f.exists():
                rules.append(f"@font-face{{font-family:'{family}';font-weight:{weight};src:url('{f.as_uri()}');unicode-range:{VIETNAMESE_RANGE}}}")
    return "\n".join(rules)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--font-dir", type=Path)
    parser.add_argument("brands", nargs="*")
    args = parser.parse_args()

    css = font_css(args.font_dir) if args.font_dir else ""
    pages = sorted(p for p in ROOT.glob("design-md/*/preview/*.html") if p.stem != "tokens")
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
