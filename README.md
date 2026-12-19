# Awesome DESIGN.md Asia

[English](README.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md)

[![Brands](https://img.shields.io/badge/DESIGN.md-17_brands-111?style=flat-square)](#collection) [![Phone + desktop](https://img.shields.io/badge/samples-phone_%2B_desktop-111?style=flat-square)](#collection) [![lint](https://github.com/Eliot5566/awesome-design-md-asia/actions/workflows/lint.yml/badge.svg)](https://github.com/Eliot5566/awesome-design-md-asia/actions/workflows/lint.yml) [![License: MIT](https://img.shields.io/badge/license-MIT-111?style=flat-square)](LICENSE) [![Stars](https://img.shields.io/github/stars/Eliot5566/awesome-design-md-asia?style=flat-square)](https://github.com/Eliot5566/awesome-design-md-asia/stargazers)

DESIGN.md files that teach AI coding agents what popular Asian apps look like, from Tokyo to Taipei to Jakarta, including the part most design files skip: how to set Chinese, Japanese, Korean, Thai and Vietnamese text properly.

Drop one into your project, tell your agent to follow it, and the screens it builds will look like a Taiwanese shopping app, a Korean fintech flow or a Southeast Asian food delivery app instead of a generic Western SaaS dashboard.

**[Browse the gallery →](https://eliot5566.github.io/awesome-design-md-asia/)** Every brand on one page, with color swatches you can copy and phone and desktop samples.

![Sample screens built from seventeen DESIGN.md files](docs/hero.png)

*Phone screens (390 px) built by following each DESIGN.md. App names, products and prices are fictional; no brand artwork is used.*

Every brand also has a desktop web version (1280 px). The same DESIGN.md covers both: each file has a Desktop Layout section measured from the brand's desktop site, plus responsive rules for the sizes in between.

![Desktop pages built from the same seventeen DESIGN.md files](docs/hero-desktop.png)

## Why this exists

[awesome-design-md](https://github.com/VoltAgent/awesome-design-md) collects DESIGN.md files for well-known brands, but almost all of them are Western web products. Asian consumer apps look different: denser lists, one strong brand color, bottom tab bars, prices printed on photos, promo ribbons, and text in scripts with their own rules for line breaking, punctuation and spacing. An agent that only knows Western patterns gets those wrong.

Every file here is:

- **Measured, not guessed.** Colors, type sizes and radii come from computed styles on each brand's public website. The pages and date are listed in a `Sources & Measurement` section, and anything not measured is marked as a recommendation.
- **Script-aware.** Each file links to shared [typography rules](#typography-rules) for its market's language.
- **Lint-clean.** Every file passes `npx @google/design.md lint` with zero errors, checked in CI.

## Collection

| Brand | Market | Category | One-line look |
| --- | --- | --- | --- |
| [Dcard](design-md/dcard/) | Taiwan | Community | White post blocks on gray, translucent-black text, one sky blue |
| [momo](design-md/momo/) | Taiwan | E-commerce | Magenta search pill and prices, dense promo tiles, 21px sale prices |
| [LINE](design-md/line/) | Japan, Taiwan, Thailand | Messaging, sticker store | White lists, charcoal nav bar, one bright green for prices and actions |
| [Mercari](design-md/mercari/) | Japan | Secondhand marketplace | Three-column photo grid, price pills on images, one red for actions |
| [Toss](design-md/toss/) | Korea | Fintech | One thing per screen, huge bold amounts, one blue button |
| [Grab](design-md/grab/) | Southeast Asia | Food delivery, super app | Food photos first, green promo ribbons, warm gray page |
| [PayPay](design-md/paypay/) | Japan | Payments | Red for the brand, blue for every button, big bold Japanese headlines |
| [MUJI](design-md/muji/) | Japan | Lifestyle retail | Beige and white, square corners, no shadows, quiet gray text |
| [UNIQLO](design-md/uniqlo/) | Japan, Taiwan | Apparel e-commerce | Light-weight headings, 3:4 photos on gray, red only for sale prices |
| [Traveloka](design-md/traveloka/) | Southeast Asia | Travel booking | Service icon grid, coupon cards, one blue for booking |
| [KakaoTalk](design-md/kakaotalk/) | Korea | Messaging, gift shop | Yellow for the main action, a near-black button beside it, red sale percentages |
| [Rakuten Ichiba](design-md/rakuten/) | Japan | Online mall | Dense 12px text, 4px corners, one crimson for prices and actions |
| [Agoda](design-md/agoda/) | Asia | Hotel and travel booking | Blue search pill, floating white cards, red prices, green deal tags |
| [Gojek](design-md/gojek/) | Indonesia | Super app | Bold green, navy sections, one color pair per service line |
| [Klook](design-md/klook/) | Asia | Activities and travel experiences | One orange for search and deals, bordered photo cards, violet rating chips |
| [Cookpad](design-md/cookpad/) | Japan | Recipe community | Warm beige, white recipe cards, bold titles over gray ingredients |
| [Carousell](design-md/carousell/) | Southeast Asia | Secondhand marketplace | Charcoal and gray, square listing photos, teal search, one red Sell button |

Next up: Shopee, Naver, Coupang, Pinkoi. Their public pages could not be measured this round (sign-in walls or bot checks). [Vote or request a brand](../../issues).

## Typography rules

Shared rules that every brand file points to: font stacks, line height, letter spacing, line breaking, punctuation, and number, currency and date formats.

| File | Language |
| --- | --- |
| [typography/zh-tw.md](typography/zh-tw.md) | Traditional Chinese (Taiwan) |
| [typography/ja.md](typography/ja.md) | Japanese |
| [typography/ko.md](typography/ko.md) | Korean |
| [typography/th.md](typography/th.md) | Thai |
| [typography/vi.md](typography/vi.md) | Vietnamese |
| [typography/id.md](typography/id.md) | Indonesian and Malay |

## How to use

One line, no install:

```bash
curl -fsSL https://raw.githubusercontent.com/Eliot5566/awesome-design-md-asia/main/design-md/toss/DESIGN.md -o DESIGN.md
```

Replace `toss` with any folder name in `design-md/`. Or step by step:

1. Copy `design-md/<brand>/DESIGN.md` into the root of your project.
2. Tell your agent: "Follow DESIGN.md for all UI work."
3. If the UI is in an Asian language, also copy the matching file from `typography/` and mention it.
4. Say whether you want a phone screen or a desktop web page. The agent will use the Desktop Layout and Responsive Behavior sections for wide screens.

Works with any agent that reads project files: Claude Code, Codex, Cursor, Gemini CLI, Google Stitch.

To turn the tokens into code:

```bash
npx @google/design.md export --format css-tailwind design-md/toss/DESIGN.md
```

## Ground rules

- These are unofficial design analyses. They are not affiliated with or endorsed by any company named here. See [DISCLAIMER.md](DISCLAIMER.md).
- No logos, characters, illustrations, screenshots or proprietary fonts are included. Where a brand uses a proprietary font, the file names a free substitute.
- Where a brand publishes a design system under terms that only allow browsing, or limit use to its own platform, that material is not used as a source.

## Contributing

Corrections with a measured source are very welcome. New brands start as an issue. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE) for the text in this repository. Brand names and trademarks belong to their owners.
