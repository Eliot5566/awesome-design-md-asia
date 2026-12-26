"""Write skill/asia-design-md/SKILL.md from the README collection table, so the
skill always lists every brand in the repo.

    python3 scripts/build_skill.py
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ROW = re.compile(r"^\| \[(?P<name>[^\]]+)\]\(design-md/(?P<slug>[^/]+)/\) \| (?P<market>[^|]+) \| (?P<category>[^|]+) \| (?P<look>[^|]+) \|$")
RAW = "https://raw.githubusercontent.com/Eliot5566/awesome-design-md-asia/main"
LANG = {"ja": "ja", "ko": "ko", "zh-Hant-TW": "zh-tw", "zh-Hant-HK": "zh-tw", "th": "th", "vi": "vi", "id": "id"}


def main() -> None:
    rows = []
    for line in (ROOT / "README.md").read_text().splitlines():
        m = ROW.match(line)
        if not m:
            continue
        screen = (ROOT / "design-md" / m["slug"] / "preview" / "screen.html").read_text()
        lang = re.search(r'<html lang="([^"]+)"', screen)
        typo = LANG.get(lang.group(1) if lang else "en", "")
        rows.append(f"| `{m['slug']}` | {m['name']} | {m['market'].strip()} | {m['category'].strip()} | {m['look'].strip()} | {('`' + typo + '`') if typo else '-'} |")
    body = f"""---
name: asia-design-md
description: Style UI after a popular Asian app (Taiwan, Japan, Korea, Southeast Asia) by fetching its DESIGN.md and typography rules from awesome-design-md-asia. Use when the user wants a screen or page that looks like an Asian consumer app, names one of the brands listed here, or needs CJK, Thai or Vietnamese text set properly.
---

# Asia DESIGN.md

This skill gives you {len(rows)} DESIGN.md files measured from the public websites of popular Asian apps, plus typography rules for Asian scripts. Each file covers phone screens and desktop web pages.

## Steps

1. Pick the brand. If the user named one, use it. Otherwise choose from the table by market, category and look, say which one you chose and why in one line, and offer one alternative.
2. Fetch the files into the project root:

```bash
curl -fsSL {RAW}/design-md/<slug>/DESIGN.md -o DESIGN.md
curl -fsSL {RAW}/typography/<typography>.md -o typography-<typography>.md   # when the table lists one
```

3. Read DESIGN.md fully before writing UI: the YAML tokens, then Layout (including Desktop Layout), Components, Do's and Don'ts and the Agent Prompt Guide. Read the typography file for font stacks, line height, line breaking and number formats.
4. Build with the tokens. Use the exact hex values, sizes and radii; use the font stack as written, with the free substitute where the brand font is proprietary.
5. Keep it unofficial: fictional app name, people, products and prices; no logos, characters or brand artwork. Never imitate a real sign-in, payment or account page.
6. For a phone screen use a 390px wide layout; for desktop follow Layout > Desktop Layout. Check contrast notes in Colors and use the AA alternatives the file gives where text must be read.

## Brands

| slug | Brand | Market | Category | Look | typography |
| --- | --- | --- | --- | --- | --- |
{chr(10).join(rows)}

Gallery with phone and desktop samples: https://eliot5566.github.io/awesome-design-md-asia/
"""
    out = ROOT / "skill" / "asia-design-md"
    out.mkdir(parents=True, exist_ok=True)
    (out / "SKILL.md").write_text(body)
    print("wrote", out / "SKILL.md", len(rows), "brands")


if __name__ == "__main__":
    main()
