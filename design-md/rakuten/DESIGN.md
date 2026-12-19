---
version: alpha
name: Rakuten-Ichiba-design-analysis
description: Japan's largest online shopping mall, built for scanning. A white page packed with small 12px Japanese text, thin gray borders, 4px corners and one crimson (#BF0000) used for prices, the search button and the login button. Prices set the number in a sans-serif numeral face with the 円 unit smaller and bold. Section headings are short and bold, links are a muted blue, and the overall feel is a busy, trustworthy department store rather than a minimal app.

colors:
  primary: "#BF0000"
  on-primary: "#FFFFFF"
  ink: "#333333"
  sub: "#666666"
  muted: "#717171"
  link: "#0078B5"
  border: "#EBEBEB"
  input-fill: "#F7F7F7"
  surface: "#F7F7F7"
  canvas: "#FFFFFF"
  overlay: "rgba(0, 0, 0, 0.7)"

typography:
  section-heading:
    fontFamily: "Meiryo, 'Hiragino Kaku Gothic ProN', 'Noto Sans JP', sans-serif"
    fontSize: 20px
    fontWeight: 700
    lineHeight: 1.3
  price:
    fontFamily: "Roboto, 'Noto Sans JP', sans-serif"
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1
    fontFeature: "'tnum'"
  rank-number:
    fontFamily: "Roboto, 'Noto Sans JP', sans-serif"
    fontSize: 20px
    fontWeight: 700
    lineHeight: 1
    fontFeature: "'tnum'"
  price-unit:
    fontFamily: "Meiryo, 'Hiragino Kaku Gothic ProN', 'Noto Sans JP', sans-serif"
    fontSize: 12px
    fontWeight: 700
    lineHeight: 1.3
  title:
    fontFamily: "Meiryo, 'Hiragino Kaku Gothic ProN', 'Noto Sans JP', sans-serif"
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.3
  button:
    fontFamily: "Meiryo, 'Hiragino Kaku Gothic ProN', 'Noto Sans JP', sans-serif"
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.3
  body:
    fontFamily: "Meiryo, 'Hiragino Kaku Gothic ProN', 'Noto Sans JP', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.3
  label:
    fontFamily: "Meiryo, 'Hiragino Kaku Gothic ProN', 'Noto Sans JP', sans-serif"
    fontSize: 13px
    fontWeight: 700
    lineHeight: 1.3
  caption:
    fontFamily: "Meiryo, 'Hiragino Kaku Gothic ProN', 'Noto Sans JP', sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.3
  caption-bold:
    fontFamily: "Meiryo, 'Hiragino Kaku Gothic ProN', 'Noto Sans JP', sans-serif"
    fontSize: 12px
    fontWeight: 700
    lineHeight: 1.3

rounded:
  sm: 4px
  md: 8px
  lg: 24px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  section: 32px
  page-margin: 12px

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    height: 48px
  button-primary-large:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.sm}"
    height: 56px
  button-primary-small:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.sm}"
    height: 32px
  button-secondary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    height: 48px
  search-field:
    backgroundColor: "{colors.input-fill}"
    textColor: "{colors.sub}"
    typography: "{typography.body}"
    height: 40px
  search-button:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    size: 40px
  page:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
  section-heading:
    textColor: "{colors.ink}"
    typography: "{typography.section-heading}"
  product-card:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.sm}"
  product-name:
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
  price:
    textColor: "{colors.primary}"
    typography: "{typography.price}"
  price-unit:
    textColor: "{colors.primary}"
    typography: "{typography.price-unit}"
  shop-name:
    textColor: "{colors.muted}"
    typography: "{typography.caption}"
  link:
    textColor: "{colors.link}"
    typography: "{typography.body}"
  rank-number:
    textColor: "{colors.ink}"
    typography: "{typography.rank-number}"
  tab:
    textColor: "{colors.muted}"
    typography: "{typography.body}"
  tab-active:
    textColor: "{colors.ink}"
    typography: "{typography.title}"
  tab-indicator:
    backgroundColor: "{colors.primary}"
    height: 2px
  carousel-button:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
    size: 32px
  meta-label:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
  muted-text:
    textColor: "{colors.muted}"
    typography: "{typography.caption}"
  surface-band:
    backgroundColor: "{colors.surface}"
  image-overlay:
    backgroundColor: "{colors.overlay}"
  divider:
    backgroundColor: "{colors.border}"
---

# Rakuten Ichiba-inspired design analysis

> Unofficial design analysis written from the public Rakuten Ichiba website (www.rakuten.co.jp). Not affiliated with, endorsed by, or provided by Rakuten Group. No logos, point-back seal artwork, campaign banners or brand fonts are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

Rakuten Ichiba is a mall of tens of thousands of independent shops, and its top page reads like a department store directory: rankings, deals, campaigns and categories, all on one long white page. The look is the opposite of a minimal fintech app:

- **Dense on purpose.** Most text is 12px Japanese at a 1.3 line height. Japanese shoppers expect to compare many items quickly, and the layout serves that.
- **One crimson.** Rakuten red (`{colors.primary}`, #BF0000) is the price color, the search button and the login button. It appears hundreds of times on one page, but always for "money" or "go".
- **Charcoal text, thin gray lines.** Text is #333333, borders are 1px light gray, and corners are a small 4px almost everywhere.
- **Numbers in a Latin numeral face.** Prices use a Roboto-style numeral font in medium weight, with `円` set smaller and bold after it.
- **Plain links.** "See more" links are a muted blue (#0078B5), not red.

Use this file for Japanese e-commerce marketplaces, ranking pages and deal-heavy shopping screens.

## Colors

### Brand & Accent

- **Rakuten red (`{colors.primary}`, #BF0000):** prices, the search button, primary buttons, the active tab indicator. White on this red is 6.5:1, good for any text size.

### Surface

- **Canvas (`{colors.canvas}`):** the page and every card.
- **Input fill (`{colors.input-fill}`, #F7F7F7):** the search field, with a 1px #EBEBEB border.
- **Overlay (`{colors.overlay}`):** 70% black over images for captions.

### Text

- **Ink (`{colors.ink}`, #333333):** almost all text, including product names and headings.
- **Sub (`{colors.sub}`, #666666):** input text and secondary lines.
- **Muted (`{colors.muted}`, #717171):** inactive tabs, empty states, shop names.
- **Link (`{colors.link}`, #0078B5):** "see more" and "see the ranking" links.

### Borders

- **Border (`{colors.border}`, #EBEBEB):** 1px lines and input borders, plus an 8% black border on some cards.
- A darker #8F8F8F appears only as a 2px outline on small round option buttons.

## Typography

### Font Family

- Japanese text uses the system stack Meiryo, Hiragino Kaku Gothic ProN. That is free to use as is; add Noto Sans JP for systems without either.
- Numbers use Rakuten's own numeral font (served as `RakutenRoboto`). Substitute **Roboto** (Apache 2.0) or Noto Sans JP numerals.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.section-heading}` | 20px | 700 | 1.3 | Section headings ("人気商品ランキング") |
| `{typography.rank-number}` | 20px | 700 | 1 | Ranking positions, numeral face |
| `{typography.price}` | 16px | 500 | 1 | Price numbers, numeral face |
| `{typography.title}` | 14px | 700 | 1.3 | Card titles, active tab |
| `{typography.button}` | 14px | 700 | 1.3 | Button labels |
| `{typography.body}` | 14px | 400 | 1.3 | Body, links, inputs |
| `{typography.label}` | 13px | 700 | 1.3 | Small bold labels |
| `{typography.price-unit}` | 12px | 700 | 1.3 | `円` and `円〜` after a price |
| `{typography.caption}` | 12px | 400 | 1.3 | Product names, shop names, most text |
| `{typography.caption-bold}` | 12px | 700 | 1.3 | Small buttons, emphasis |


### Principles

- 12px is the default size, not a footnote size. Keep line height at 1.3 so dense lists stay compact.
- Prices: number at 16px/500 in the numeral face, unit at 12px/700 in the Japanese face, both red. Use `円〜` for "from" prices.
- Headings are short nouns, bold, and never larger than about 20px on the top page.

### CJK Font Stacks

- Japanese (primary market): Meiryo, Hiragino Kaku Gothic ProN, Noto Sans JP. Follow [typography/ja.md](../../typography/ja.md), but note that Rakuten's measured 1.3 line height is tighter than that file's body recommendation; keep 1.3 for dense lists and use 1.6 or more for paragraphs.
- If you localize into Traditional Chinese, follow [typography/zh-tw.md](../../typography/zh-tw.md) and use NT$ before the number instead of 円 after it.

### Line Breaking & Punctuation

- Product names are long and keyword-stuffed in Japanese marketplaces. Clamp them to two or three lines with an ellipsis.
- Full-width Japanese punctuation in text, half-width digits in prices: `2,846円`.

### Note on Font Substitutes

Replace RakutenRoboto with Roboto. Do not recreate the point-back seal artwork or campaign logos; draw a plain circle badge if you need one.

## Layout

### Spacing System

Tight. 4px and 8px between elements inside a card, 12 to 16px between cards, about 32px between sections (recommended values, matched to the measured density).

### Grid & Container

- **Desktop:** a full-width header with a long search bar, then sections of horizontal product rows. Product photos are square, about 172px wide on a 1024px screen.
- **Mobile (recommended):** two or three columns of products, 12px page margins.
- **Search bar:** a 40px field with #F7F7F7 fill and a 1px border, square on the right side, joined to a 40px red button with an icon, rounded only on its right side.

### Desktop Layout

Measured on www.rakuten.co.jp at a 1024px viewport:

- **Header:** the wordmark, a long 40px search bar (#F7F7F7 field joined to a red 40px button) and small header links with a 32px red login button.
- **Sections:** stacked horizontal rows on one long white page: deals (スーパーDEAL), rankings with genre tabs and a red underline, campaigns. Product photos are square, about 172px wide.
- **Ranking cards:** the rank number at 20px bold in the numeral face plus `位`, a square photo, a two-line 12px name, and the price in red.

See [preview/desktop.html](preview/desktop.html). The left genre column and the deal box in the preview are recommendations.

### Whitespace Philosophy

Use whitespace to separate sections, not items. Inside a section, show as many products as fit.

## Elevation & Depth

Mostly flat with thin borders. Floating elements use soft shadows: `0 1.25px 6px rgba(0, 0, 0, 0.2)` on small carousel buttons and `0 3px 15px rgba(0, 0, 0, 0.2)` on popovers.

## Shapes

- 4px (`{rounded.sm}`) for buttons, cards, inputs and tags. This is the dominant radius by far.
- 8px (`{rounded.md}`) for a few larger panels.
- 24px (`{rounded.lg}`) for 48px round option buttons.
- Circles (`{rounded.full}`) for 32px carousel arrows.

## Motion & Micro-interaction

A thin red bar animates under the active tab. Everything else is static. Recommended: keep it that way, and honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Tone:** polite and promotional Japanese: `楽天会員登録(無料)`, `会員登録で楽天ポイントが貯まる、使える。`
- **Points everywhere:** point-back percentages (`20%ポイントバック`) appear on product cards as round seals.
- **Links:** `〜をもっと見る`, `〜を見る`.
- **Money:** `2,846円`, `19,500円〜`.

## Components

### Buttons

- **Primary (`button-primary`):** red fill, white 14px bold label, 4px radius, 48px tall. Measured on the login button in the header menu.
- **Large (`button-primary-large`):** 56px tall, 16px label, for form submits.
- **Small (`button-primary-small`):** 32px tall, 12px label, in the header.
- **Secondary (`button-secondary`):** white with a 1px border and dark text, same sizes (recommended).

### Search

`search-field` plus `search-button`, joined into one 40px bar. Placeholder text in #666666.

### Product Card

Square photo, optional round point-back seal over the corner, two-line product name in 12px ink, shop name in muted 12px, then the price in red (`price` + `price-unit`). No card border or shadow.

### Ranking

The ranking section has a row of genre tabs (`リアルタイム`, `総合`, `食品`, ...) with the 2px red bar under the active one. Each ranked card shows the position as a large bold number in the numeral face plus `位` (`rank-number`). Ranking numbers are ink, not red; red stays on the price.

### Tabs

Text tabs in muted gray; the active tab is ink and bold with a 2px red bar under it.

## Do's and Don'ts

- Do use red for prices and the main action, and nothing decorative.
- Do keep text small and dense; 12px is normal here.
- Do set prices as numeral face plus small bold unit.
- Do keep corners at 4px.
- Don't add large rounded cards or heavy shadows.
- Don't use red for links; links are blue.
- Don't reproduce Rakuten logos, point seals or campaign artwork.

## Responsive Behavior

### Breakpoints

Recommended: two columns under 480px, three to four up to 1024px, five or more above.

### Touch Targets

Buttons are 32 to 56px tall. On mobile, give small links and tabs at least 44px of hit area even when the text is 12px.

### Collapsing Strategy

Horizontal product rows scroll sideways on mobile instead of wrapping. The search bar stays full width at the top.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #BF0000
- Main text: `{colors.ink}` #333333
- Secondary text: `{colors.sub}` #666666
- Page or main surface: `{colors.canvas}` #FFFFFF
- Other roles: `{colors.muted}` #717171, `{colors.link}` #0078B5, `{colors.border}` #EBEBEB, `{colors.input-fill}` #F7F7F7, `{colors.surface}` #F7F7F7
- Font: Meiryo; see Typography for the full stack and any free substitute.
- Corners: sm 4px, md 8px, lg 24px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional Japanese shopping mall app: a search bar, a "人気商品ランキング" section with genre tabs, and four ranked products with photo, rank, long product name, price in yen, shop name and point or review info, then a "もっと見る" button. Use emoji for product photos. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional Japanese shopping mall app: a search bar, a "人気商品ランキング" section with genre tabs, and four ranked products with photo, rank, long product name, price in yen, shop name and point or review info, then a "もっと見る" button. Use emoji for product photos. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Rakuten Ichiba's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-18 from computed styles on www.rakuten.co.jp (top page, logged out) at a 1024px viewport, after scrolling to load the deal and ranking sections.
- Mobile pages and the Rakuten Ichiba app were not measured.

## Known Gaps

- No measurements from product detail, cart or checkout pages.
- Mobile layout, grid columns, page margins and section spacing are recommendations.
- The point-back seal is an image; its colors are not given.
