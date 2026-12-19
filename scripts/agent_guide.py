"""Write the "Agent Prompt Guide" section of every DESIGN.md.

The section is generated from each file's YAML tokens and from the brand's
prompt in prompts/demo.md, so it always matches the values above it. Run it
after changing tokens or prompts:

    python3 scripts/agent_guide.py
"""

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
HEADING = "## Agent Prompt Guide"
ROW = re.compile(r"^\| \[(?P<name>[^\]]+)\]\(design-md/(?P<slug>[^/]+)/\) \|")

TEXT_KEYS = ["ink", "title", "body", "text"]
SUB_KEYS = ["sub", "secondary", "meta", "muted", "body-secondary"]
PAGE_KEYS = ["page", "canvas", "background", "surface", "bg"]
SKIP = {"primary", "on-primary", "white", "black", "on-brand", "on-accent"}


def brands() -> list[tuple[str, str]]:
    out = []
    for line in (ROOT / "README.md").read_text().splitlines():
        m = ROW.match(line)
        if m:
            out.append((m["name"], m["slug"]))
    return out


def prompts() -> dict[str, str]:
    found: dict[str, str] = {}
    head = None
    for line in (ROOT / "prompts" / "demo.md").read_text().splitlines():
        if line.startswith("## "):
            head = line[3:].split(" (")[0].strip().lower()
        elif head and line.startswith("> ") and head not in found:
            found[head] = line[2:].strip()
    return found


def front(text: str) -> dict:
    return yaml.safe_load(text.split("---", 2)[1])


def first(colors: dict, keys: list[str]) -> tuple[str, str] | None:
    for k in keys:
        if k in colors:
            return k, colors[k]
    return None


def family(fm: dict) -> str:
    typo = fm.get("typography", {})
    spec = typo.get("body") or next(iter(typo.values()), {})
    generic = {"-apple-system", "blinkmacsystemfont", "system-ui", "sans-serif", "serif", "segoe ui", "roboto", "arial", "helvetica", "helvetica neue"}
    for part in spec.get("fontFamily", "").split(","):
        part = part.strip().strip("'\"")
        if part and part.lower() not in generic:
            return part
    return "the system UI font"


def section(name: str, fm: dict, prompt: str | None, tip: str) -> str:
    c = fm.get("colors", {})
    lines = [HEADING, "", "### Quick Reference", ""]
    if "primary" in c:
        lines.append(f"- Primary color: `{{colors.primary}}` {c['primary']}")
    used = {"primary", "on-primary"}
    for label, keys in (("Main text", TEXT_KEYS), ("Secondary text", SUB_KEYS), ("Page or main surface", PAGE_KEYS)):
        hit = first(c, keys)
        if hit:
            used.add(hit[0])
            lines.append(f"- {label}: `{{colors.{hit[0]}}}` {hit[1]}")
    accents = [(k, v) for k, v in c.items() if isinstance(v, str) and k not in used and k not in SKIP and not k.startswith("on-")][:5]
    if accents:
        lines.append("- Other roles: " + ", ".join(f"`{{colors.{k}}}` {v}" for k, v in accents))
    fam = family(fm)
    if fam:
        lines.append(f"- Font: {fam}; see Typography for the full stack and any free substitute.")
    radii = fm.get("rounded", {})
    if radii:
        lines.append("- Corners: " + ", ".join(f"{k} {v}" for k, v in radii.items()))
    dark = c.get("dark")
    if isinstance(dark, dict):
        lines.append("- Dark mode (measured): " + ", ".join(f"`{{colors.dark.{k}}}` {v}" for k, v in dark.items()))
    lines += ["", "### Example Prompts", ""]
    if prompt:
        phone = prompt if "DESIGN.md" in prompt else prompt + " Follow DESIGN.md."
        desktop = phone.replace("Build a single mobile HTML page", "Build a single desktop web page, 1280px wide,")
        desktop = desktop.replace("Follow DESIGN.md.", "Follow DESIGN.md, including the Desktop Layout section.")
        lines += [f"- Phone screen: \"{phone}\"", f"- Desktop page: \"{desktop}\""]
    lines += [
        f"- Restyle existing code: \"Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section.\"",
        "",
        "### Iteration Tips",
        "",
        f"- When a detail is off, name the section to check, for example \"recheck Typography > {tip}\" or \"use the components listed under Components\".",
        "- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.",
        f"- Keep the product, people and prices fictional and leave out {name}'s logo and artwork, as the note at the top of this file says.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    ps = prompts()
    for name, slug in brands():
        path = ROOT / "design-md" / slug / "DESIGN.md"
        text = path.read_text()
        fm = front(text)
        key = next((k for k in ps if k == name.lower() or k.replace(" ", "") == slug or slug in k.replace(" ", "")), None)
        tip = "CJK Font Stacks" if "### CJK Font Stacks\n\nNot applicable" not in text else "Line Breaking & Punctuation"
        block = section(name, fm, ps.get(key) if key else None, tip)
        if HEADING in text:
            text = re.sub(r"## Agent Prompt Guide\n.*?(?=\n## )", block.rstrip("\n") + "\n", text, flags=re.S)
        else:
            text = text.replace("\n## Sources & Measurement", "\n" + block + "\n## Sources & Measurement", 1)
        path.write_text(text)
        print(f"{slug}: {'prompt' if key else 'NO PROMPT'}")


if __name__ == "__main__":
    main()
