# Awesome Asia DESIGN.md

[English](README.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md)

DESIGN.md files that teach AI coding agents what popular Asian apps look like, including the part most design files skip: how to set Chinese, Japanese and Korean text properly.

Drop one into your project, tell your agent to follow it, and the screens it builds will look like a LINE-style sticker store, a Mercari-style marketplace or a Toss-style payment flow instead of a generic Western SaaS dashboard.

![Sample screens built from the LINE, Mercari and Toss files](docs/hero.png)

*Sample screens built by following each DESIGN.md. App names, products and prices are fictional; no brand artwork is used.*

## Why this exists

[awesome-design-md](https://github.com/VoltAgent/awesome-design-md) collects DESIGN.md files for well-known brands, but almost all of them are Western web products. Asian consumer apps look different: denser lists, one strong brand color, bottom tab bars, price badges on photos, and copy in CJK scripts with their own rules for line breaking, punctuation and spacing. An agent that only knows Western patterns gets those wrong.

Every file here is:

- **Measured, not guessed.** Colors, type sizes and radii come from computed styles on each brand's public website, with the pages and date listed in a `Sources & Measurement` section.
- **CJK-aware.** Each file links to shared rules for [Traditional Chinese](cjk/zh-tw.md), [Japanese](cjk/ja.md) and [Korean](cjk/ko.md): font stacks, line height, tracking, punctuation and number formats.
- **Lint-clean.** Every file passes `npx @google/design.md lint` with zero errors, checked in CI.

## Collection

| Brand | Market | Category | One-line look |
| --- | --- | --- | --- |
| [LINE](design-md/line/) | JP, TW, TH | Messaging, sticker store | White lists, charcoal nav bar, one bright green for prices and actions |
| [Mercari](design-md/mercari/) | JP | Secondhand marketplace | Three-column photo grid, price pills on images, one red for actions |
| [Toss](design-md/toss/) | KR | Fintech | One thing per screen, huge bold amounts, one blue button |

Next up: PayPay, MUJI, UNIQLO, KakaoTalk, Dcard, Shopee, Grab. [Vote or request a brand](../../issues).

## How to use

1. Copy `design-md/<brand>/DESIGN.md` into the root of your project.
2. Tell your agent: "Follow DESIGN.md for all UI work."
3. For CJK interfaces, also copy the matching file from `cjk/` and mention it.

Works with any agent that reads project files: Claude Code, Codex, Cursor, Gemini CLI, Google Stitch.

To turn the tokens into code:

```bash
npx @google/design.md export --format css-tailwind design-md/toss/DESIGN.md
```

## Ground rules

- These are unofficial design analyses. They are not affiliated with or endorsed by any company named here. See [DISCLAIMER.md](DISCLAIMER.md).
- No logos, characters, illustrations, screenshots or proprietary fonts are included. Where a brand uses a proprietary font, the file names a free substitute.
- Where a brand publishes a design system under terms that only allow browsing, that material is not used as a source.

## Contributing

Corrections with a measured source are very welcome. New brands start as an issue. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE) for the text in this repository. Brand names and trademarks belong to their owners.
