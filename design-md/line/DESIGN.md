---
version: alpha
name: LINE-design-analysis
description: The everyday messenger of Japan, Taiwan and Thailand, seen through its public web surfaces. Plain white and near-white canvases, near-black text, and one bright green (#06C755) used for primary actions, prices and the brand mark's world. Headings on the brand site use the rounded, friendly LINE Seed typeface; product surfaces such as the sticker store fall back to plain system sans-serif and stay dense and list-based. Navigation bars are charcoal (#313131), tabs are underlined rather than boxed, and corners are small (4 to 8px) except for 16px cards on the brand site. The tone is approachable and simple rather than premium.

colors:
  primary: "#06C755"
  price: "#00CA57"
  on-primary: "#FFFFFF"
  accent-blue: "#6388FF"
  new-badge: "#FF334B"
  ink: "#000000"
  heading: "#1E1E1E"
  body: "#313131"
  muted: "#616161"
  muted-soft: "#737373"
  disabled: "#999999"
  tab-inactive: "#87898C"
  creator-link: "#2D86B2"
  canvas: "#FFFFFF"
  canvas-soft: "#F7F8F9"
  surface: "#EFEFEF"
  surface-muted-text: "#777777"
  hairline: "#F2F2F2"
  border: "#E0E0E0"
  nav-bar: "#313131"
  on-nav-bar: "#FFFFFF"

typography:
  display:
    fontFamily: "'LINE Seed JP', 'LINE Seed TW', 'LINE Seed Sans KR', 'LINE Seed Sans', 'Noto Sans JP', sans-serif"
    fontSize: 40px
    fontWeight: 700
    lineHeight: 1.2
  headline-lg:
    fontFamily: "'LINE Seed JP', 'LINE Seed TW', 'LINE Seed Sans', 'Noto Sans JP', sans-serif"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.3
  headline-md:
    fontFamily: "-apple-system, 'Helvetica Neue', Arial, 'Hiragino Sans', 'PingFang TC', 'Noto Sans JP', 'Noto Sans TC', sans-serif"
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.25
  title:
    fontFamily: "-apple-system, 'Helvetica Neue', Arial, 'Hiragino Sans', 'PingFang TC', 'Noto Sans JP', 'Noto Sans TC', sans-serif"
    fontSize: 15px
    fontWeight: 700
    lineHeight: 1.25
  body-lg:
    fontFamily: "-apple-system, 'Helvetica Neue', Arial, 'Hiragino Sans', 'PingFang TC', 'Noto Sans JP', 'Noto Sans TC', sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.6
  body-md:
    fontFamily: "-apple-system, 'Helvetica Neue', Arial, 'Hiragino Sans', 'PingFang TC', 'Noto Sans JP', 'Noto Sans TC', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.4
  label:
    fontFamily: "-apple-system, 'Helvetica Neue', Arial, 'Hiragino Sans', 'PingFang TC', 'Noto Sans JP', 'Noto Sans TC', sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.25
  caption:
    fontFamily: "-apple-system, 'Helvetica Neue', Arial, 'Hiragino Sans', 'PingFang TC', 'Noto Sans JP', 'Noto Sans TC', sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.25
  price:
    fontFamily: "-apple-system, 'Helvetica Neue', Arial, 'Hiragino Sans', 'PingFang TC', 'Noto Sans JP', 'Noto Sans TC', sans-serif"
    fontSize: 15px
    fontWeight: 700
    lineHeight: 1.25
  tab-active:
    fontFamily: "-apple-system, 'Helvetica Neue', Arial, 'Hiragino Sans', 'PingFang TC', 'Noto Sans JP', 'Noto Sans TC', sans-serif"
    fontSize: 15px
    fontWeight: 700
    lineHeight: 1.25

rounded:
  sm: 4px
  md: 8px
  lg: 16px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  page-margin: 16px
  row-height: 110px
  nav-height: 44px
  thumbnail: 76px

components:
  nav-bar:
    backgroundColor: "{colors.nav-bar}"
    textColor: "{colors.on-nav-bar}"
    typography: "{typography.headline-md}"
    height: 44px
  tab:
    textColor: "{colors.tab-inactive}"
    typography: "{typography.tab-active}"
    height: 44px
  tab-active:
    textColor: "{colors.body}"
    typography: "{typography.tab-active}"
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.title}"
    rounded: "{rounded.md}"
    height: 48px
  button-accent:
    backgroundColor: "{colors.accent-blue}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
  button-neutral:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.surface-muted-text}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
  product-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.title}"
    height: 110px
  product-thumbnail:
    size: 76px
  product-creator:
    textColor: "{colors.body}"
    typography: "{typography.label}"
  product-price:
    textColor: "{colors.price}"
    typography: "{typography.price}"
  new-corner-badge:
    backgroundColor: "{colors.new-badge}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption}"
  brand-page:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.heading}"
    typography: "{typography.body-lg}"
  brand-hero-title:
    textColor: "{colors.heading}"
    typography: "{typography.display}"
  brand-section-title:
    textColor: "{colors.heading}"
    typography: "{typography.headline-lg}"
  brand-card:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
  meta-text:
    textColor: "{colors.muted}"
    typography: "{typography.body-md}"
  secondary-text:
    textColor: "{colors.muted-soft}"
    typography: "{typography.body-md}"
  disabled-text:
    textColor: "{colors.disabled}"
  creator-link:
    textColor: "{colors.creator-link}"
    typography: "{typography.label}"
---

# LINE-inspired design analysis

> Unofficial design analysis written from LINE's public websites (line.me and LINE STORE). Not affiliated with, endorsed by, or provided by LY Corporation. No logos, stickers, characters or other brand assets are included. LINE Seed is referenced by name only; it is a free font under the SIL Open Font License. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

LINE is the default messenger for much of Japan, Taiwan and Thailand, and its visual identity is built to feel like a friendly utility rather than a premium product:

- **One green.** The brand green (`{colors.primary}`, #06C755) marks primary actions and prices. Almost everything else is white, near-white and charcoal.
- **Rounded but not soft.** The LINE Seed typeface has rounded terminals and is used for big headings on the brand site. Product UI keeps corners small (4 to 8px) and relies on system fonts.
- **Lists over cards.** The sticker store, LINE's most visible public product surface, is a plain list of rows: square thumbnail, creator name, bold title, green price, chevron. No card containers, no shadows.
- **Charcoal navigation.** Top bars are a dark charcoal (#313131) with white titles and icons, which makes the colorful sticker art below stand out.
- **Multilingual by default.** The same screens ship in Japanese, Traditional Chinese, Korean, Thai and English, so layouts must survive strings of very different lengths.

Use this file to build sticker or content stores, official account pages, campaign pages and settings-style screens that should feel like LINE.

## Colors

### Brand & Accent

- **LINE Green (`{colors.primary}`, #06C755):** primary buttons and highlighted tiles on LINE STORE.
- **Price green (`{colors.price}`, #00CA57):** prices in product lists. Slightly brighter than the button green.
- **Accent blue (`{colors.accent-blue}`, #6388FF):** secondary promotional buttons on the store home (for example a trending-stickers tile). Never compete with green on the same row.
- **New badge red (`{colors.new-badge}`):** the small triangular "N" corner flag on new items.

### Surface

- **Canvas (`{colors.canvas}`):** product pages.
- **Canvas soft (`{colors.canvas-soft}`, #F7F8F9):** the brand site background, with white cards on top.
- **Surface (`{colors.surface}`, #EFEFEF):** neutral buttons and chips, paired with `{colors.surface-muted-text}` (#777777) labels.
- **Nav bar (`{colors.nav-bar}`, #313131):** top navigation bars on mobile product pages.

### Text

- **Ink (`{colors.ink}`):** product titles in lists.
- **Heading (`{colors.heading}`, #1E1E1E):** brand-site headings and body.
- **Body (`{colors.body}`, #313131):** creator names, active tabs.
- **Muted (`{colors.muted}`, #616161), Muted soft (`{colors.muted-soft}`, #737373), Disabled (`{colors.disabled}`, #999999):** descending levels of secondary text.
- **Tab inactive (`{colors.tab-inactive}`, #87898C):** unselected tabs.

### Hairlines & Borders

- **Hairline (`{colors.hairline}`, #F2F2F2)** for row dividers; **Border (`{colors.border}`, #E0E0E0)** for inputs and outlined controls.

### Contrast note

White on #06C755 measures about 2.3:1, below WCAG AA even for large text. LINE uses it anyway for short bold labels on its own buttons. If you need AA compliance, keep the green as the button fill but enlarge and bolden the label, or use the green for icons and prices on white and put dark text on light-green surfaces instead. Do not set body text in green.

## Typography

### Font Family

- **LINE Seed** (JP, TW, Sans KR, Sans for Latin and Thai) is LINE's corporate typeface, free under the SIL OFL and available on Google Fonts and Fontsource. The brand site uses it for large headings. Its rounded corners are the most recognizable typographic signal of the brand.
- **System sans-serif** for product UI. The store sets Helvetica Neue and Arial on desktop and the device's default sans-serif on mobile, which means Hiragino on iPhone in Japanese and PingFang TC in Traditional Chinese.

### Hierarchy

| Token | Size | Weight | Use |
| --- | --- | --- | --- |
| `{typography.display}` | 40px | 700 | Brand-site hero headings (LINE Seed) |
| `{typography.headline-lg}` | 24px | 700 | Brand-site section headings (LINE Seed) |
| `{typography.headline-md}` | 18px | 700 | Nav bar titles, store section headings |
| `{typography.title}` | 15px | 700 | Product titles in lists |
| `{typography.tab-active}` | 15px | 700 | Tabs |
| `{typography.price}` | 15px | 700 | Prices |
| `{typography.body-lg}` | 16px | 400 | Brand-site paragraphs |
| `{typography.body-md}` | 14px | 400 | Store body text |
| `{typography.label}` | 13px | 400 | Creator names, small buttons |
| `{typography.caption}` | 12px | 400 | Metadata |

### Principles

- Bold (700) for anything a user scans for: titles, prices, active tabs. Regular for everything else. Medium weights are rare.
- Product titles are clamped to one line with an ellipsis.
- Keep LINE Seed for display sizes. Body text in LINE Seed looks like a campaign page, not the product.

### CJK Font Stacks

- Japanese: LINE Seed JP for headings; `"Hiragino Sans", "Noto Sans JP"` for UI. Follow [typography/ja.md](../../typography/ja.md).
- Traditional Chinese: LINE Seed TW for headings; `"PingFang TC", "Noto Sans TC", "Microsoft JhengHei"` for UI. Follow [typography/zh-tw.md](../../typography/zh-tw.md). LINE's Taiwan store uses `NT$72` price formatting and full-width brackets in titles (`（聯名）`).
- Korean: LINE Seed Sans KR for headings; `"Apple SD Gothic Neo", "Noto Sans KR"` for UI with `word-break: keep-all`. Follow [typography/ko.md](../../typography/ko.md).

### Line Breaking & Punctuation

Product titles mix creator names in Latin script with CJK titles (`貓貓蟲-咖波 x 表情貼小傢伙`). Do not force spaces into existing product names; follow the source string.

### Note on Font Substitutes

LINE Seed is free; load it from Google Fonts (LINE Seed JP) or Fontsource (all variants). If unavailable, `"M PLUS Rounded 1c"` (JP) is a reasonable rounded substitute.

## Layout

### Spacing System

Spacing follows a 4px base. Page side margin is 16px on mobile.

### Grid & Container

- **Store lists:** full-width rows about 110px tall: 76px square thumbnail on the left with 16px margin, a text column (creator, title, price) and a chevron on the right.
- **Store home:** horizontally scrolling shelves of square sticker thumbnails under section headings.
- **Brand site:** centered content on the soft gray canvas, white cards with 16px corners.

### Desktop Layout

Measured at 1280px on the sticker store home (store.line.me, Traditional Chinese):

- **Header:** a 36px campaign strip, then a 71px charcoal (#313131) bar with the wordmark, a dark search field and text links (最新資訊, 願望清單, 登入) on the right.
- **Two columns:** a 250px left sidebar of grouped links (group labels 14px/600 in #BEC0C7, links 14px/600 black, the current page in green #00B84F) and the content area starting at about 290px.
- **Shelves:** a section heading at 18px/700 with a `顯示更多` link (13px, #2D86B2) on the right, then a grid of 120px square sticker thumbnails, six per row with 56px gaps, and a two-line 14px title in #737373 under each. A round red NEW badge sits on the top right of new items.
- The desktop shelves show no prices; prices appear on lists and detail pages.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

The product pages are compact; whitespace comes mostly from the thumbnail artwork, which is drawn on transparent backgrounds. The brand site is more generous, with large headings and wide margins.

## Elevation & Depth

Flat. Rows are separated by white space and light hairlines, the nav bar by its dark color, sections by the gray canvas. Only small details carry a shadow, such as a 1px bottom shadow (`0 1px 0 rgba(0, 0, 0, 0.1)`) under some headers.

## Shapes

- 4px for small controls and inputs on the brand site.
- 8px for store buttons and tiles.
- 16px for brand-site cards.
- The "N" new badge is a small right triangle in the top-left corner of a thumbnail, not a pill.

## Motion & Micro-interaction

Simple and mostly static. Animated items are marked by a small play icon on the thumbnail rather than autoplaying in the list. Honor `prefers-reduced-motion` and do not autoplay animated content when it is set.

## Voice & Content Strategy

- **Tone:** friendly and short. Store tabs are single words (熱門, 新增, 類別 on the Taiwan store).
- **Buttons:** short verb phrases naming the outcome, such as `友だち追加` (add friend) on the Japanese store.
- **Prices:** currency symbol attached to the number, in green: `NT$72`, `¥120`.
- **Badges:** single letters: a red N corner flag for new items and a small purple P badge on some items.

## Components

### Nav Bar

`nav-bar`: 44px, charcoal background, centered white title in 18px/700, menu and home icons on the left, search icon on the right. A promotional strip can sit above it.

### Tabs

Three or four equal-width text tabs on white. Inactive tabs are `{colors.tab-inactive}`; the active tab is `{colors.body}` in bold with a thick charcoal underline across the full tab width.

### Product Row

`product-row`: 110px tall. 76px square thumbnail (transparent artwork on white, with a small play icon for animated items and the triangular `new-corner-badge` when new), then a text column: creator name in 13px, title in 15px/700 black clamped to one line, price in 15px/700 green. A light gray chevron sits on the right. Rows are divided by `{colors.hairline}`.

### Buttons

- **Primary (`button-primary`):** green fill, white bold label, 8px radius.
- **Accent (`button-accent`):** blue fill for secondary promotions.
- **Neutral (`button-neutral`):** light gray fill, gray label, 8px radius, for low-priority links such as creator tools.

### Brand Cards

`brand-card`: white, 16px radius, on the soft gray canvas, with a LINE Seed heading and a short paragraph.

## Do's and Don'ts

- Do use green for one thing per row: the primary action or the price.
- Do keep product pages flat and list-based.
- Do use LINE Seed only at heading sizes.
- Don't draw or imitate LINE's characters, stickers, logo or speech-bubble mark. Use your own artwork.
- Don't put green text on long passages; it fails contrast.
- Don't add drop shadows to rows or thumbnails.

## Responsive Behavior

### Breakpoints

The store serves a separate mobile layout to phones: tabs and rows instead of the desktop shelves.

### Touch Targets

Rows are 110px tall and tabs 44px. Keep icon buttons in the nav bar at least 44px square.

### Collapsing Strategy

On mobile, categories become a tab (類別 on the Taiwan store) and search collapses into the nav-bar icon.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #06C755
- Main text: `{colors.ink}` #000000
- Secondary text: `{colors.muted}` #616161
- Page or main surface: `{colors.canvas}` #FFFFFF
- Other roles: `{colors.price}` #00CA57, `{colors.accent-blue}` #6388FF, `{colors.new-badge}` #FF334B, `{colors.heading}` #1E1E1E, `{colors.body}` #313131
- Font: LINE Seed JP; see Typography for the full stack and any free substitute.
- Corners: sm 4px, md 8px, lg 16px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional sticker store app. Show the "熱門" tab of the official sticker list with six sticker packs: thumbnail, creator, title and price in NT$. Use emoji for the artwork. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional sticker store app. Show the "熱門" tab of the official sticker list with six sticker packs: thumbnail, creator, title and price in NT$. Use emoji for the artwork. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out LINE's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-16 from computed styles on line.me/en (brand site), store.line.me/home/ja (desktop store) and the LINE STORE official sticker list in Traditional Chinese in a 375px mobile viewport.
- LINE publishes a design system site whose terms limit use to browsing. It was not used as a source, and no values or text here are copied from it.
- The LINE messenger app itself (chat list, chat room, wallet) is not available on the web and was not measured.
- Desktop layout measured on 2026-12-18 from store.line.me/stickershop/home/general/zh-Hant at a 1280px viewport. A promotional dialog was closed first.

## Known Gaps

- No chat bubble, chat list or call screen tokens. Those screens are app-only.
- Dark mode was not measured.
