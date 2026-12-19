"""Build the static gallery site into site/.

Reads the collection table in README.md and every design-md/<brand>/DESIGN.md,
then writes site/index.html, one page per brand and WebP copies of the
preview images. GitHub Actions publishes site/ to GitHub Pages.

    python scripts/build_site.py
"""

from __future__ import annotations

import html
import json
import re
import shutil
from pathlib import Path

import yaml
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site"
REPO = "Eliot5566/awesome-design-md-asia"
RAW = f"https://raw.githubusercontent.com/{REPO}/main"
GITHUB = f"https://github.com/{REPO}"
SITE_URL = "https://eliot5566.github.io/awesome-design-md-asia/"

ROW = re.compile(
    r"^\| \[(?P<name>[^\]]+)\]\(design-md/(?P<slug>[^/]+)/\) \| (?P<market>[^|]+) \| (?P<category>[^|]+) \| (?P<look>[^|]+) \|$"
)


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def read_brands() -> list[dict]:
    brands = []
    for line in (ROOT / "README.md").read_text(encoding="utf-8").splitlines():
        m = ROW.match(line.strip())
        if not m:
            continue
        slug = m["slug"]
        text = (ROOT / "design-md" / slug / "DESIGN.md").read_text(encoding="utf-8")
        front = yaml.safe_load(text.split("---", 2)[1])
        brands.append(
            {
                "slug": slug,
                "name": m["name"],
                "market": m["market"].strip(),
                "category": m["category"].strip(),
                "look": m["look"].strip(),
                "description": front.get("description", ""),
                "colors": front.get("colors", {}),
                "typography": front.get("typography", {}),
                "components": len(front.get("components", {}) or {}),
                "lines": text.count("\n"),
            }
        )
    return brands


def webp(src: Path, dst: Path, width: int) -> None:
    im = Image.open(src).convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    dst.parent.mkdir(parents=True, exist_ok=True)
    im.save(dst, "WEBP", quality=82, method=6)


def swatches(colors: dict, limit: int | None = None) -> str:
    items = [(k, v) for k, v in colors.items() if isinstance(v, str) and v.startswith("#")]
    if limit:
        items = items[:limit]
    return "".join(
        f'<span class="sw" style="background:{esc(v)}" title="{esc(k)} {esc(v)}"></span>'
        for k, v in items
    )


def install_cmd(slug: str) -> str:
    return f"curl -fsSL {RAW}/design-md/{slug}/DESIGN.md -o DESIGN.md"


CSS = """
:root{--ink:#16181d;--sub:#5b616e;--line:#e6e6e3;--bg:#fbfaf7;--card:#fff;--accent:#e0442b;--radius:14px;
--font:Inter,"Noto Sans TC","Noto Sans JP","Noto Sans KR",-apple-system,"Segoe UI",sans-serif}
*{box-sizing:border-box}body{margin:0;font-family:var(--font);color:var(--ink);background:var(--bg);line-height:1.55}
a{color:inherit}main{max-width:1240px;margin:0 auto;padding:0 24px 80px}
header.top{display:flex;align-items:center;gap:16px;max-width:1240px;margin:0 auto;padding:18px 24px}
header.top .logo{font-weight:800;text-decoration:none;font-size:17px}
header.top nav{margin-left:auto;display:flex;gap:18px;font-size:14px}
header.top nav a{text-decoration:none;color:var(--sub)}
.hero{padding:56px 0 28px}
.hero h1{font-size:clamp(34px,5vw,58px);line-height:1.08;letter-spacing:-0.03em;margin:0 0 16px;max-width:900px}
.hero p{font-size:19px;color:var(--sub);max-width:760px;margin:0 0 24px}
.stats{display:flex;gap:28px;flex-wrap:wrap;margin:8px 0 28px;color:var(--sub);font-size:14px}
.stats b{display:block;font-size:28px;color:var(--ink);letter-spacing:-0.02em}
.btns{display:flex;gap:10px;flex-wrap:wrap}
.btn{display:inline-flex;align-items:center;gap:8px;height:44px;padding:0 18px;border-radius:999px;border:1px solid var(--ink);background:var(--ink);color:#fff;text-decoration:none;font-weight:600;font-size:15px;cursor:pointer;font-family:inherit}
.btn.ghost{background:transparent;color:var(--ink)}
.bar{position:sticky;top:0;z-index:5;background:var(--bg);display:flex;gap:8px;flex-wrap:wrap;align-items:center;padding:14px 0;border-bottom:1px solid var(--line);margin-bottom:24px}
.chip{height:34px;padding:0 14px;border-radius:999px;border:1px solid var(--line);background:#fff;font:inherit;font-size:14px;cursor:pointer}
.chip.on{background:var(--ink);color:#fff;border-color:var(--ink)}
.bar .sp{flex:1}
.bar input{height:34px;border-radius:999px;border:1px solid var(--line);padding:0 14px;font:inherit;font-size:14px;width:200px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:20px}
.grid.desk{grid-template-columns:repeat(auto-fill,minmax(380px,1fr))}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);overflow:hidden;text-decoration:none;display:flex;flex-direction:column;transition:transform .15s,box-shadow .15s}
.card:hover{transform:translateY(-2px);box-shadow:0 10px 30px rgba(20,20,20,.08)}
.card .shot{background:#f1f0ec;display:flex;justify-content:center;align-items:flex-start;overflow:hidden;aspect-ratio:4/5}
.grid.desk .card .shot{aspect-ratio:16/10}
.card img{width:100%;height:100%;object-fit:cover;object-position:top}
.card .meta{padding:14px 16px 16px}
.card h3{margin:0 0 2px;font-size:18px}
.card .mk{font-size:13px;color:var(--sub)}
.card p{font-size:14px;color:var(--sub);margin:8px 0 10px}
.sw{display:inline-block;width:22px;height:22px;border-radius:6px;margin-right:4px;border:1px solid rgba(0,0,0,.08)}
.phone .d,.desk .p{display:none}
footer{max-width:1240px;margin:0 auto;padding:30px 24px;color:var(--sub);font-size:13px;border-top:1px solid var(--line)}
.bp h1{font-size:clamp(32px,4.5vw,50px);letter-spacing:-0.03em;margin:8px 0 6px}
.bp .lead{font-size:18px;color:var(--sub);max-width:820px}
.code{display:flex;align-items:center;gap:10px;background:#16181d;color:#e9e9e4;border-radius:12px;padding:12px 14px;font:13px/1.4 ui-monospace,SFMono-Regular,Menlo,monospace;overflow:auto;margin:18px 0}
.code code{flex:1;white-space:nowrap}
.code button{flex:none;height:30px;border-radius:8px;border:0;padding:0 12px;font:600 13px var(--font);cursor:pointer}
.dk{font-size:11px;font-weight:600;background:#18181b;color:#fff;border-radius:99px;padding:2px 8px;vertical-align:3px;margin-left:6px}
.shots{display:grid;grid-template-columns:minmax(0,300px) minmax(0,1fr);gap:20px;margin:26px 0 36px;align-items:start}
.shots figure{margin:0;background:#fff;border:1px solid var(--line);border-radius:var(--radius);overflow:hidden}
.shots img{width:100%;display:block}
.shots figcaption{font-size:13px;color:var(--sub);padding:8px 12px;border-top:1px solid var(--line)}
h2.s{font-size:24px;letter-spacing:-0.02em;margin:36px 0 14px}
.colors{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px}
.colors button{all:unset;cursor:pointer;background:#fff;border:1px solid var(--line);border-radius:12px;overflow:hidden}
.colors .c{height:64px}
.colors .t{padding:8px 10px;font-size:12px}
.colors .t b{display:block;font-size:13px}
table{border-collapse:collapse;width:100%;background:#fff;border:1px solid var(--line);border-radius:12px;overflow:hidden;font-size:14px}
td,th{padding:10px 12px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
th{font-size:12px;color:var(--sub);font-weight:600}
.toast{position:fixed;left:50%;bottom:28px;transform:translateX(-50%);background:var(--ink);color:#fff;padding:10px 16px;border-radius:999px;font-size:14px;opacity:0;transition:opacity .2s;pointer-events:none}
.toast.on{opacity:1}
@media (max-width:720px){.shots{grid-template-columns:1fr}.bar input{width:100%}}
"""

JS = """
function toast(t){const e=document.querySelector('.toast');e.textContent=t;e.classList.add('on');setTimeout(()=>e.classList.remove('on'),1400)}
function copy(t,msg){navigator.clipboard.writeText(t).then(()=>toast(msg||'Copied'))}
"""


def page(title: str, desc: str, body: str, path_prefix: str, og: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{esc(og)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/inter@5/latin.css">
<style>{CSS}</style>
</head>
<body>
<header class="top"><a class="logo" href="{path_prefix}">Awesome DESIGN.md Asia</a>
<nav><a href="{path_prefix}#gallery">Gallery</a><a href="{GITHUB}/tree/main/typography">Typography</a><a href="{GITHUB}">GitHub ★</a></nav></header>
{body}
<footer>Unofficial design analyses written from public websites. Not affiliated with or endorsed by any brand; no logos, artwork or fonts are included. App names and content in the sample screens are fictional. MIT License. <a href="{GITHUB}/blob/main/DISCLAIMER.md">Disclaimer</a></footer>
<div class="toast"></div>
<script>{JS}</script>
</body>
</html>
"""


def build() -> None:
    brands = read_brands()
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "img").mkdir(parents=True)
    for b in brands:
        prev = ROOT / "design-md" / b["slug"] / "preview"
        webp(prev / "screen.png", OUT / "img" / f"{b['slug']}-phone.webp", 600)
        webp(prev / "desktop.png", OUT / "img" / f"{b['slug']}-desktop.webp", 1600)
        b["dark"] = (prev / "screen-dark.png").exists()
        if b["dark"]:
            webp(prev / "screen-dark.png", OUT / "img" / f"{b['slug']}-phone-dark.webp", 600)
        shutil.copy(ROOT / "design-md" / b["slug"] / "DESIGN.md", OUT / "img" / f"{b['slug']}-DESIGN.md")
        (OUT / b["slug"]).mkdir(parents=True, exist_ok=True)
        shutil.copy(prev / "tokens.html", OUT / b["slug"] / "tokens.html")
    webp(ROOT / "docs" / "hero.png", OUT / "img" / "og.webp", 1200)
    shutil.copy(ROOT / "docs" / "social-preview.png", OUT / "og.png")

    markets = sorted({m.strip() for b in brands for m in b["market"].split(",")})
    langs = len(list((ROOT / "typography").glob("*.md")))
    og = SITE_URL + "og.png"

    cards = []
    for b in brands:
        mk = [m.strip() for m in b["market"].split(",")]
        cards.append(
            f"""<a class="card" href="{b['slug']}/" data-market="{esc('|'.join(mk))}" data-q="{esc((b['name']+' '+b['market']+' '+b['category']).lower())}">
<div class="shot"><img class="p" loading="lazy" src="img/{b['slug']}-phone.webp" alt="{esc(b['name'])}-inspired phone screen"><img class="d" loading="lazy" src="img/{b['slug']}-desktop.webp" alt="{esc(b['name'])}-inspired desktop page"></div>
<div class="meta"><h3>{esc(b['name'])}{' <span class="dk">Dark mode</span>' if b.get('dark') else ''}</h3><div class="mk">{esc(b['market'])} · {esc(b['category'])}</div><p>{esc(b['look'])}</p><div>{swatches(b['colors'], 7)}</div></div></a>"""
        )
    chips = '<button class="chip on" data-m="">All</button>' + "".join(
        f'<button class="chip" data-m="{esc(m)}">{esc(m)}</button>' for m in markets
    )
    body = f"""<main>
<section class="hero">
<h1>Design systems of Asia's most-used apps, as DESIGN.md files your AI agent can follow.</h1>
<p>Drop one file into your project and Claude Code, Cursor or Codex will build screens that look like a Taiwanese shopping app, a Korean fintech flow or a Japanese marketplace, with Chinese, Japanese, Korean, Thai and Vietnamese text set properly.</p>
<div class="stats"><div><b>{len(brands)}</b>brands</div><div><b>{len(markets)}</b>markets</div><div><b>{langs}</b>typography guides</div><div><b>2</b>sizes: phone and desktop</div></div>
<div class="btns"><a class="btn" href="{GITHUB}">★ Star on GitHub</a><a class="btn ghost" href="#gallery">Browse the gallery</a></div>
</section>
<div class="bar" id="gallery">{chips}<span class="sp"></span><input type="search" placeholder="Search brands" aria-label="Search brands"><button class="chip on" data-v="phone">Phone</button><button class="chip" data-v="desk">Desktop</button></div>
<div class="grid phone">{''.join(cards)}</div>
</main>
<script>
const grid=document.querySelector('.grid');let market='',q='';
function apply(){{document.querySelectorAll('.card').forEach(c=>{{const okM=!market||c.dataset.market.split('|').includes(market);const okQ=!q||c.dataset.q.includes(q);c.style.display=okM&&okQ?'':'none'}})}}
document.querySelectorAll('[data-m]').forEach(b=>b.onclick=()=>{{document.querySelectorAll('[data-m]').forEach(x=>x.classList.remove('on'));b.classList.add('on');market=b.dataset.m;apply()}});
document.querySelectorAll('[data-v]').forEach(b=>b.onclick=()=>{{document.querySelectorAll('[data-v]').forEach(x=>x.classList.remove('on'));b.classList.add('on');grid.className='grid '+b.dataset.v}});
document.querySelector('.bar input').oninput=e=>{{q=e.target.value.toLowerCase().trim();apply()}};
</script>"""
    (OUT / "index.html").write_text(
        page(
            "Awesome DESIGN.md Asia: design systems of Asian apps for AI coding agents",
            f"{len(brands)} DESIGN.md files for Asian apps (Toss, LINE, Mercari, Grab and more), measured from public sites, with phone and desktop samples and CJK typography rules.",
            body,
            "./",
            og,
        ),
        encoding="utf-8",
    )

    for b in brands:
        colors = "".join(
            f'<button onclick="copy(\'{esc(v)}\',\'Copied {esc(v)}\')"><div class="c" style="background:{esc(v)}"></div><div class="t"><b>{esc(k)}</b>{esc(v)}</div></button>'
            for k, v in b["colors"].items()
            if isinstance(v, str)
        )
        rows = "".join(
            f"<tr><td><b>{esc(k)}</b></td><td>{esc(t.get('fontSize',''))}</td><td>{esc(t.get('fontWeight',''))}</td><td>{esc(t.get('lineHeight',''))}</td><td>{esc(t.get('letterSpacing','0'))}</td></tr>"
            for k, t in b["typography"].items()
            if isinstance(t, dict)
        )
        cmd = install_cmd(b["slug"])
        dark_fig = (
            f'<div class="shots"><figure><img loading="lazy" src="../img/{b["slug"]}-phone-dark.webp" alt="Phone sample screen, dark theme">'
            f'<figcaption>Dark theme, measured from the live site. <a href="{GITHUB}/blob/main/design-md/{b["slug"]}/preview/screen-dark.html">Source</a></figcaption></figure></div>'
            if b.get("dark")
            else ""
        )
        body = f"""<main class="bp">
<p class="mk" style="margin-top:24px;color:var(--sub)"><a href="../">Gallery</a> / {esc(b['market'])} · {esc(b['category'])}</p>
<h1>{esc(b['name'])}-inspired DESIGN.md</h1>
<p class="lead">{esc(b['description'])}</p>
<div class="code"><code>{esc(cmd)}</code><button onclick="copy({esc(json.dumps(cmd))},'Install command copied')">Copy</button></div>
<div class="btns"><a class="btn" href="../img/{b['slug']}-DESIGN.md" download="DESIGN.md">Download DESIGN.md</a><a class="btn ghost" href="tokens.html">Token catalog</a><a class="btn ghost" href="{GITHUB}/blob/main/design-md/{b['slug']}/DESIGN.md">Read on GitHub</a><button class="btn ghost" onclick="copy('Follow DESIGN.md for all UI work.','Prompt copied')">Copy agent prompt</button></div>
<div class="shots"><figure><img loading="lazy" src="../img/{b['slug']}-phone.webp" alt="Phone sample screen"><figcaption>Phone, 390 px. <a href="{GITHUB}/blob/main/design-md/{b['slug']}/preview/screen.html">Source</a></figcaption></figure>
<figure><img loading="lazy" src="../img/{b['slug']}-desktop.webp" alt="Desktop sample page"><figcaption>Desktop, 1280 px. <a href="{GITHUB}/blob/main/design-md/{b['slug']}/preview/desktop.html">Source</a></figcaption></figure></div>
{dark_fig}
<h2 class="s">Colors <span style="font-size:14px;color:var(--sub);font-weight:400">click to copy</span></h2>
<div class="colors">{colors}</div>
<h2 class="s">Type scale</h2>
<table><tr><th>Token</th><th>Size</th><th>Weight</th><th>Line height</th><th>Tracking</th></tr>{rows}</table>
<p style="color:var(--sub);font-size:14px;margin-top:24px">{b['components']} component definitions and {b['lines']} lines in total, including layout, desktop layout, voice, do's and don'ts, and measurement sources. Sample screens use fictional app names and content.</p>
</main>"""
        d = OUT / b["slug"]
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(
            page(
                f"{b['name']}-inspired DESIGN.md · Awesome DESIGN.md Asia",
                b["description"][:200],
                body,
                "../",
                og,
            ),
            encoding="utf-8",
        )
    (OUT / ".nojekyll").write_text("")
    print(f"built {len(brands)} brand pages into {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    build()
