---
version: alpha
name: Kurly-design-analysis
description: Korea's early-morning grocery delivery store. Deep purple (#5F0080) for the header, search outline and brand labels, tall portrait product photos on white, a plain outlined cart button under every photo, orange discount rates (#FA622F), and cool blue-gray neutrals set in Pretendard.

colors:
  primary: "#5F0080"
  on-primary: "#FFFFFF"
  primary-soft: "#672091"
  lilac: "#BD76FF"
  lilac-text: "#7A2FC0"
  sale: "#FA622F"
  sale-text: "#C93C0C"
  ink: "#222222"
  body: "#333333"
  sub: "#565E67"
  muted: "#848F9A"
  muted-text: "#6A747E"
  faint: "#A7B2BC"
  image-placeholder: "#ECEFF3"
  tile: "#F2F5F8"
  border: "#DFE4EB"
  tab-bar: "#FCFCFC"
  canvas: "#FFFFFF"

typography:
  section-desktop:
    fontFamily: "Pretendard, -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', Helvetica, 'Malgun Gothic', sans-serif"
    fontSize: 28px
    fontWeight: 600
    lineHeight: 1.29
  section:
    fontFamily: "Pretendard, -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', Helvetica, 'Malgun Gothic', sans-serif"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.44
  section-note:
    fontFamily: "Pretendard, -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', Helvetica, 'Malgun Gothic', sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.38
  product-desktop:
    fontFamily: "Pretendard, -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', Helvetica, 'Malgun Gothic', sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.38
  price-desktop:
    fontFamily: "Pretendard, -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', Helvetica, 'Malgun Gothic', sans-serif"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.38
  price:
    fontFamily: "Pretendard, -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', Helvetica, 'Malgun Gothic', sans-serif"
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.43
  product:
    fontFamily: "Pretendard, -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', Helvetica, 'Malgun Gothic', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.43
  button:
    fontFamily: "Pretendard, -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', Helvetica, 'Malgun Gothic', sans-serif"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.43
  strike:
    fontFamily: "Pretendard, -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', Helvetica, 'Malgun Gothic', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.43
  toggle:
    fontFamily: "Pretendard, -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', Helvetica, 'Malgun Gothic', sans-serif"
    fontSize: 13px
    fontWeight: 600
    lineHeight: 1.38
  caption:
    fontFamily: "Pretendard, -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', Helvetica, 'Malgun Gothic', sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.33
  tag:
    fontFamily: "Pretendard, -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', Helvetica, 'Malgun Gothic', sans-serif"
    fontSize: 10px
    fontWeight: 600
    lineHeight: 1.4

rounded:
  xs: 4px
  sm: 6px
  md: 8px
  tile: 16px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  section: 80px
  page-margin: 16px

components:
  page:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
  phone-header:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    height: 104px
  promo-strip:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.product}"
    height: 42px
  store-toggle:
    backgroundColor: "{colors.lilac}"
    textColor: "{colors.primary}"
    typography: "{typography.toggle}"
    rounded: "{rounded.full}"
    height: 28px
  store-toggle-active:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary-soft}"
    typography: "{typography.toggle}"
    rounded: "{rounded.full}"
    height: 28px
  search-field:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.section-note}"
    rounded: "{rounded.md}"
    height: 48px
  nav-tab:
    textColor: "{colors.muted-text}"
    typography: "{typography.product}"
  nav-tab-active:
    textColor: "{colors.primary-soft}"
    typography: "{typography.button}"
  shortcut-tile:
    backgroundColor: "{colors.tile}"
    textColor: "{colors.sub}"
    typography: "{typography.caption}"
    rounded: "{rounded.tile}"
    size: 44px
  section-title:
    textColor: "{colors.ink}"
    typography: "{typography.section}"
  section-title-desktop:
    textColor: "{colors.ink}"
    typography: "{typography.section-desktop}"
  see-all-link:
    textColor: "{colors.primary-soft}"
    typography: "{typography.product}"
  product-image:
    backgroundColor: "{colors.image-placeholder}"
  cart-button:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    height: 32px
  product-name:
    textColor: "{colors.ink}"
    typography: "{typography.product}"
  original-price:
    textColor: "{colors.muted-text}"
    typography: "{typography.strike}"
  discount-rate:
    textColor: "{colors.sale-text}"
    typography: "{typography.price}"
  price:
    textColor: "{colors.ink}"
    typography: "{typography.price}"
  review-count:
    textColor: "{colors.muted-text}"
    typography: "{typography.caption}"
  exclusive-tag:
    backgroundColor: "{colors.image-placeholder}"
    textColor: "{colors.primary}"
    typography: "{typography.tag}"
    rounded: "{rounded.xs}"
    height: 20px
  photo-badge:
    backgroundColor: "{colors.lilac-text}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    height: 32px
  notice-dot:
    backgroundColor: "{colors.sale}"
    rounded: "{rounded.full}"
    size: 16px
  delivery-box:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.product}"
    rounded: "{rounded.sm}"
    height: 32px
  tab-bar:
    backgroundColor: "{colors.tab-bar}"
    textColor: "{colors.ink}"
    height: 45px
  outline:
    backgroundColor: "{colors.border}"
  measured-muted:
    textColor: "{colors.muted}"
    typography: "{typography.product}"
  measured-faint:
    textColor: "{colors.faint}"
    typography: "{typography.strike}"
---

# Kurly-inspired design analysis

> Unofficial design analysis written from Kurly's public website (kurly.com). Not affiliated with, endorsed by, or provided by Kurly Corp. No logos, product photos, illustrations or brand artwork are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

Kurly (컬리, formerly Market Kurly) sells groceries delivered before morning. It looks closer to a food magazine than to a discount mall:

- **One deep purple.** #5F0080 fills the phone header and the desktop promo strip, outlines the search field and colors small brand labels. Product cards stay neutral.
- **Tall photos.** Product images are portrait (249 x 320px on desktop) with square corners and no frame.
- **A cart button on every card.** `담기` (add) sits right under the photo as a white button with a thin outline, so people can fill a basket from the home page.
- **Orange only for discounts.** The rate is #FA622F bold, next to a near-black price.
- **Blue-gray neutrals.** Secondary text and tiles lean slightly blue (#848F9A, #ECEFF3), which keeps the purple from feeling heavy.

Use this file for groceries, food, home goods and curated retail.

## Colors

### Brand

- **Purple (`{colors.primary}`, #5F0080):** header, promo strip, search outline, delivery highlight. White on it is 11.6:1.
- **Soft purple (`{colors.primary-soft}`, #672091):** active tab and `전체보기` links on phones, 9.5:1.
- **Lilac (`{colors.lilac}`, #BD76FF):** the badge on photos (`공동구매특가`). White on it is 2.9:1; this file adds **`{colors.lilac-text}` (#7A2FC0)** as a badge fill, 7.0:1. The inactive half of the phone store switch is a lighter lilac, `rgba(203, 147, 255, 0.7)` over the purple.

### Price

- **Sale orange (`{colors.sale}`, #FA622F):** discount rates and the `N` dot, 3.0:1 on white. **`{colors.sale-text}` (#C93C0C)** is an added darker orange at 5.0:1 for the 14px rate on phones.

### Neutrals

- **Ink (`{colors.ink}`, #222222):** names, prices, buttons. **Sub (`{colors.sub}`, #565E67):** shortcut labels.
- **Muted (`{colors.muted}`, #848F9A):** inactive tabs and section notes, 3.2:1. **Faint (`{colors.faint}`, #A7B2BC):** struck prices and review counts, 2.1:1. Both are below AA; this file adds **`{colors.muted-text}` (#6A747E, 4.7:1)** for anything people need to read.
- **Placeholder (`{colors.image-placeholder}`, #ECEFF3)** behind images and product tags; **tile (`{colors.tile}`, #F2F5F8)** behind shortcuts and the footer.
- **Border (`{colors.border}`, #DFE4EB):** button and box outlines.

### Dark mode

Checked on 2026-12-26 at phone width with a dark system setting: the page stays light. This file does not invent a dark palette.

## Typography

### Font Family

**Pretendard** (SIL OFL), a free typeface that covers Korean and Latin, with Apple SD Gothic Neo and Malgun Gothic behind it.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.section-desktop}` | 28px | 600 | 1.29 | Desktop section titles, centered |
| `{typography.section}` | 18px | 600 | 1.44 | Phone section titles, desktop store switch |
| `{typography.section-note}` | 16px | 400 | 1.38 | Line under a section title |
| `{typography.product-desktop}` | 16px | 400 | 1.38 | Product names on desktop |
| `{typography.price-desktop}` | 16px | 700 | 1.38 | Price and discount on desktop |
| `{typography.price}` | 14px | 700 | 1.43 | Price and discount on phones |
| `{typography.product}` | 14px | 400 | 1.43 | Product names, cart button, tabs on phones |
| `{typography.button}` | 14px | 600 | 1.43 | Active tab, desktop cart button, badges |
| `{typography.strike}` | 14px | 400 | 1.43 | Original price, struck through |
| `{typography.toggle}` | 13px | 600 | 1.38 | Store switch on phones |
| `{typography.caption}` | 12px | 400 | 1.33 | Shortcut labels, review counts |
| `{typography.tag}` | 10px | 600 | 1.4 | Phone product tags; 12px on desktop |

### Principles

- Product names are regular weight; only the rate and the price are bold.
- The rate comes before the price on the same line, and the original price sits on its own line above, struck through.
- Desktop section titles are large and centered with a gray line under them; phone titles are left aligned.

### CJK Font Stacks

Follow [typography/ko.md](../../typography/ko.md). Set `lang="ko"`.

### Line Breaking & Punctuation

- Use `word-break: keep-all` so Korean words do not break in the middle.
- Put the maker in square brackets before the name: `[사미헌] 갈비탕` is the pattern.
- Attach `원` to the number without a space: `12,320원`.
- Clamp names to two lines.

## Layout

### Spacing System

4px base. Phones use 16px margins and 8px between product cards; desktop uses 16px between cards and about 80px between sections.

### Grid & Container

Measured at 375px on the home page:

- **Header (104px, purple):** an app bar in a lilac gradient (351 x 44px, 8px corners), then the store switch in the center with bell and cart icons on the right.
- **Tabs (46px, white):** text tabs, the active one in soft purple with a short bar under it.
- **Banner:** full width, 280px tall, with a dark translucent counter pill at the bottom right.
- **Shortcuts:** two rows of 44px tiles (16px corners) with 12px labels, scrolling sideways with a small progress bar.
- **Products:** cards 150px wide scrolling sideways. Photo about 194px tall, a 150 x 32px cart button, then name, original price, rate and price, and review count.
- **Tab bar:** 45px, four icons without labels.

### Desktop Layout

Measured at 1280px:

- **Container:** 1050px, from x 115 to 1165.
- **Header:** a 42px purple promo strip; a row with the logo, the two store names at 18px (the active one purple) and a 400 x 48px search field with a purple outline; then a 56px nav with the category menu on the left, seven links, and a 120 x 32px delivery box on the right. The nav sticks with `0 3px 4px rgba(0, 0, 0, 0.07)`.
- **Banner:** full width, 370px tall, with 48px round arrow buttons.
- **Sections:** a centered 28px title and a 16px gray note, then four 249px cards, 16px apart, with a 48px round arrow at the right edge.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Generous between sections, tight within a card. White space and photography do the selling.

## Elevation & Depth

Flat cards with no border or shadow. Only the sticky nav and the phone app bar (`2px 2px 10px rgba(0, 0, 0, 0.1)`) cast a shadow.

## Shapes

- Product photos: square corners.
- 6px on cart buttons and boxes, 8px on the search field, 4px on tags, 16px on shortcut tiles, full pills for the switch and counters.

## Motion & Micro-interaction

Banners rotate with a pause button beside the counter. Keep that pause control, and stop the rotation when `prefers-reduced-motion` is set.

## Voice & Content Strategy

- **Calm and specific:** `엄선한 인기 상품 최대 50%` (popular picks, up to 50% off).
- **Short actions:** `담기`, `전체보기`.
- **Delivery promise as a label:** `샛별` (dawn) in purple beside `배송안내`.

## Components

### Product Card

`product-image`, `cart-button` with a small cart icon, `product-name`, `original-price`, `discount-rate` with `price`, `review-count`, and an optional `exclusive-tag`. A `photo-badge` sits at the top left of the photo, 8px in.

### Store Switch

`store-toggle` with `store-toggle-active` as a white pill sliding over it on phones; plain text on desktop.

### Shortcut Tile

A 44px `shortcut-tile` with a simple two-tone icon and a 12px label.

### Search

`search-field` with a 1px purple outline on desktop; on phones search moves to the tab bar.

## Do's and Don'ts

- Do keep purple on the frame of the page and let the food carry the color.
- Do put the cart button on every card in a list.
- Do use portrait photos with plain backgrounds.
- Don't color the price purple or orange; only the rate is orange.
- Don't round or frame product photos.
- Don't use Kurly's logo, photos or illustrations.

## Responsive Behavior

### Breakpoints

Measured: 375px and 1280px. A recommendation in between: three cards from 768px.

### Touch Targets

The phone cart button is 150 x 32px; add 6px of hit area above and below. The store switch is 28px tall and needs the same.

### Collapsing Strategy

The desktop header becomes the purple phone header, the search field becomes a tab bar icon, category links become text tabs, and four-card rows become sideways lists.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #5F0080
- Main text: `{colors.ink}` #222222
- Secondary text: `{colors.sub}` #565E67
- Page or main surface: `{colors.canvas}` #FFFFFF
- Other roles: `{colors.primary-soft}` #672091, `{colors.lilac}` #BD76FF, `{colors.lilac-text}` #7A2FC0, `{colors.sale}` #FA622F, `{colors.sale-text}` #C93C0C
- Font: Pretendard; see Typography for the full stack and any free substitute.
- Corners: xs 4px, sm 6px, md 8px, tile 16px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional Korean grocery store: a deep purple header with an app bar and a two-way store switch, text tabs, a seasonal banner with a counter pill, a row of shortcut tiles, and a "지금 가장 많이 담는 특가" row of product cards with tall photos, an outlined "담기" button, name, struck price, orange discount rate, bold price and review count, plus a four-icon tab bar. Use emoji for products. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional Korean grocery store: a deep purple header with an app bar and a two-way store switch, text tabs, a seasonal banner with a counter pill, a row of shortcut tiles, and a "지금 가장 많이 담는 특가" row of product cards with tall photos, an outlined "담기" button, name, struck price, orange discount rate, bold price and review count, plus a four-icon tab bar. Use emoji for products. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Kurly's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-26 from computed styles on the logged-out kurly.com home page at 375px and 1280px viewports. A membership pop-up was open on desktop and left alone.
- Colors marked as added are not from the site; they are darker versions for small text.

## Known Gaps

- Product pages, the cart, checkout and the beauty store were not measured.
- Icons are described, not included.
