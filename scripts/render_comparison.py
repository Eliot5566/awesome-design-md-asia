"""Render the before/after comparison in docs/comparison/.

Each brand folder holds without.html (made by a fresh agent with only the
prompt) and with.html (a fresh agent with the prompt plus the brand's
DESIGN.md and typography file). This script screenshots both at 390 x 844
and puts them side by side in docs/comparison.png.

    python3 scripts/render_comparison.py --font-dir /tmp/fonts/node_modules
"""

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

from render_previews import font_css

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / "docs" / "comparison"
BRANDS = [("toss", "Toss"), ("mercari", "Mercari"), ("momo", "momo")]


def shoot(css: str) -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for slug, _ in BRANDS:
            for side in ("without", "with"):
                page = browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
                page.goto((DIR / slug / f"{side}.html").as_uri())
                page.add_style_tag(content=css)
                page.evaluate("document.fonts.ready")
                page.wait_for_timeout(300)
                page.screenshot(path=str(DIR / slug / f"{side}.png"))
                page.close()
        browser.close()


def compose(font_path: Path | None) -> None:
    w, h, gap, pad, label = 390, 844, 24, 40, 70
    col = w * 2 + gap
    W = pad * 2 + col * len(BRANDS) + 64 * (len(BRANDS) - 1)
    H = pad + label + 40 + h + pad
    im = Image.new("RGB", (W, H), (244, 244, 245))
    d = ImageDraw.Draw(im)
    big = ImageFont.truetype(str(font_path), 30) if font_path else ImageFont.load_default()
    small = ImageFont.truetype(str(font_path), 20) if font_path else ImageFont.load_default()
    for i, (slug, name) in enumerate(BRANDS):
        x = pad + i * (col + 64)
        d.text((x, pad), name, fill=(17, 17, 17), font=big)
        for j, side in enumerate(("without", "with")):
            shot = Image.open(DIR / slug / f"{side}.png").convert("RGB").resize((w, h), Image.LANCZOS)
            sx = x + j * (w + gap)
            text = "Without DESIGN.md" if side == "without" else "With DESIGN.md"
            d.text((sx, pad + label - 10), text, fill=(110, 110, 115) if side == "without" else (17, 17, 17), font=small)
            im.paste(shot, (sx, pad + label + 40))
    im.save(ROOT / "docs" / "comparison.png")
    print("wrote docs/comparison.png", im.size)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--font-dir", type=Path, required=True)
    args = ap.parse_args()
    shoot(font_css(args.font_dir))
    inter = args.font_dir / "@fontsource/inter/files/inter-latin-600-normal.woff2"
    ttf = Path("/tmp/inter-600.ttf")
    if inter.exists() and not ttf.exists():
        from fontTools.ttLib import TTFont

        f = TTFont(str(inter))
        f.flavor = None
        f.save(str(ttf))
    compose(ttf if ttf.exists() else None)


if __name__ == "__main__":
    main()
