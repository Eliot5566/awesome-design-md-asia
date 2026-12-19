# Contributing

Thanks for helping. Two kinds of contributions are welcome.

## Corrections (pull requests)

If a value in a DESIGN.md is wrong or out of date, open a pull request that:

1. Changes the token and any prose that mentions it.
2. Says where you measured the new value: the public URL, the date, and how (browser dev tools computed style, CSS custom property, etc.).
3. Passes `./scripts/lint_all.sh` with zero errors.

## New brands (issues first)

Open an issue with the brand, the market, and the public pages that show its product UI. A maintainer writes new brand files so the collection stays consistent. A brand is a good fit when:

- It has a large user base in its market or a well-known design.
- Its look is distinctive enough that a sample screen is recognizable without its logo.
- Its product UI can be seen on public web pages without signing in.

## Rules for every file

- **Sources:** measure from public product pages. If a brand publishes a design system or UI kit whose terms only allow browsing or restrict use to their own platform, do not use it as a source and say so in `Sources & Measurement`.
- **No assets:** no logos, characters, mascots, illustrations, icons, screenshots or font files. Name proprietary fonts and give a free substitute.
- **Naming:** `name: <Brand>-design-analysis`, and start the body with the unofficial-analysis notice.
- **Honesty:** mark anything that was not measured as a recommendation, and list it under `Known Gaps`.
- **CJK:** link to the matching file in `typography/` and only override its rules with a reason.
- **Previews:** sample screens use fictional app names and content, and never reproduce sign-in, payment or account pages of a real service.
- **Two sizes:** each brand has `preview/screen.html` (390 x 844 phone) and `preview/desktop.html` (1280 x 800 desktop web). Measure the desktop site at 1280px for the `Desktop Layout` section; if it cannot be measured, say so and mark the desktop layout as a recommendation.

## Rendering previews

```bash
pip install playwright && playwright install chromium
npm i --prefix /tmp/fonts pretendard @fontsource/line-seed-tw @fontsource/line-seed-jp @fontsource/inter @fontsource/plus-jakarta-sans
python scripts/render_previews.py --font-dir /tmp/fonts/node_modules
```

`screen.html` files render at 390 x 844 and `desktop.html` files at 1280 x 800.
- **Generated parts:** the `Agent Prompt Guide` section of each DESIGN.md, `preview/tokens.html` and `skill/asia-design-md/SKILL.md` are generated. After changing tokens, prompts or the README table, run `python3 scripts/agent_guide.py`, `python3 scripts/build_tokens.py` and `python3 scripts/build_skill.py`; CI fails if they are out of date.
