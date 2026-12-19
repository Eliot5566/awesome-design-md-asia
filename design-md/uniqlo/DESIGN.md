---
version: alpha
name: UNIQLO-design-analysis
description: Japanese everyday clothing retail, here measured on UNIQLO's Taiwan mobile store. Pure white pages, black text set light rather than bold (headings at weight 300 to 400), and pure red reserved for the logo square and sale prices. Product photography of models on pale gray backgrounds fills tall 3:4 tiles with square corners, and the information under each product is stacked tightly, with gender and size range in gray, name with item number, price, a red sale label and a star rating. A black notice bar sits on top, tabs are underlined in black, and the few buttons are white pills with thin gray borders.

colors:
  red: "#FF0000"
  red-alt: "#EE0000"
  on-red: "#FFFFFF"
  ink: "#000000"
  ink-soft: "#1B1B1B"
  sub: "#6A6A6A"
  muted: "#767676"
  canvas: "#FFFFFF"
  surface: "#F4F4F4"
  border: "#DADADA"
  border-strong: "#808080"
  notice-bar: "#000000"
  on-notice: "#FFFFFF"
  overlay: "rgba(0, 0, 0, 0.8)"

typography:
  display:
    fontFamily: "Helvetica, Arial, 'PingFang TC', 'Noto Sans TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 36px
    fontWeight: 500
    lineHeight: 1.2
  headline:
    fontFamily: "Helvetica, Arial, 'PingFang TC', 'Noto Sans TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 22px
    fontWeight: 400
    lineHeight: 1.4
  subhead:
    fontFamily: "Helvetica, Arial, 'PingFang TC', 'Noto Sans TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 20px
    fontWeight: 300
    lineHeight: 1.4
  body:
    fontFamily: "Helvetica, Arial, 'PingFang TC', 'Noto Sans TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
  price:
    fontFamily: "Helvetica, Arial, 'PingFang TC', 'Noto Sans TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.35
  tab:
    fontFamily: "Helvetica, Arial, 'PingFang TC', 'Noto Sans TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.4
  product-name:
    fontFamily: "Helvetica, Arial, 'PingFang TC', 'Noto Sans TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.5
  footer-link:
    fontFamily: "Helvetica, Arial, 'PingFang TC', 'Noto Sans TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 13px
    fontWeight: 700
    lineHeight: 1.5
  meta:
    fontFamily: "Helvetica, Arial, 'PingFang TC', 'Noto Sans TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.5

rounded:
  none: 0px
  sm: 4px
  lg: 16px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 40px
  page-margin: 16px
  grid-gap: 4px

components:
  notice-bar:
    backgroundColor: "{colors.notice-bar}"
    textColor: "{colors.on-notice}"
    typography: "{typography.product-name}"
  header:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
  logo-square:
    backgroundColor: "{colors.red}"
    textColor: "{colors.on-red}"
  tab:
    textColor: "{colors.sub}"
    typography: "{typography.tab}"
    height: 44px
  tab-active:
    textColor: "{colors.ink}"
    typography: "{typography.tab}"
  page-title:
    textColor: "{colors.ink}"
    typography: "{typography.headline}"
  section-title:
    textColor: "{colors.ink}"
    typography: "{typography.subhead}"
  product-image:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.none}"
  product-meta:
    textColor: "{colors.sub}"
    typography: "{typography.meta}"
  product-name:
    textColor: "{colors.ink}"
    typography: "{typography.product-name}"
  price:
    textColor: "{colors.ink}"
    typography: "{typography.price}"
  price-sale:
    textColor: "{colors.red}"
    typography: "{typography.price}"
  sale-label:
    textColor: "{colors.red}"
    typography: "{typography.product-name}"
  rating:
    textColor: "{colors.ink}"
    typography: "{typography.meta}"
  button-pill:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.tab}"
    rounded: "{rounded.full}"
    height: 52px
  footer-link:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink-soft}"
    typography: "{typography.footer-link}"
    height: 47px
  campaign-headline:
    textColor: "{colors.red-alt}"
    typography: "{typography.display}"
  body-text:
    textColor: "{colors.ink}"
    typography: "{typography.body}"
  placeholder-text:
    textColor: "{colors.muted}"
  modal-overlay:
    backgroundColor: "{colors.overlay}"
---

# UNIQLO-inspired design analysis

> Unofficial design analysis written from UNIQLO's public Taiwan mobile store. Not affiliated with, endorsed by, or provided by Fast Retailing or UNIQLO. No logos, product photography or proprietary fonts are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

UNIQLO sells basics, and its store looks like a well-lit shop floor: white, orderly, and full of product photos.

- **Red is a signal, not a theme.** Pure red marks the logo square and sale prices. Nothing else is red.
- **Light type.** Headings are regular or light weight (22px/400, 20px/300). The calm comes from not bolding.
- **Photos on pale gray.** Models and folded clothes are shot on light gray, in tall 3:4 tiles with square corners and tiny gaps.
- **Dense product info.** Under each photo: gender and size range, name with item number, price, a red sale label and a star rating with review count, all at 12 to 16px.
- **Black chrome.** A black notice bar on top and black underlines on active tabs.

Use this file for fashion and apparel e-commerce, product listing pages and campaign pages.

## Colors

### Brand & Accent

- **UNIQLO Red (`{colors.red}`, #FF0000):** sale prices and the sale label; the logo square. Campaign headlines on the home page use a near-identical `{colors.red-alt}` (#EE0000).

### Surface

- **Canvas** white everywhere; **Surface (`{colors.surface}`, #F4F4F4)** for footer link blocks and image backgrounds.
- **Notice bar (`{colors.notice-bar}`):** black strip with white 13px text at the very top.

### Text

- **Ink (`{colors.ink}`, #000000):** titles, names, regular prices.
- **Sub (`{colors.sub}`, #6A6A6A):** inactive tabs and product metadata.
- **Muted (`{colors.muted}`, #767676):** placeholders.

### Hairlines & Borders

`{colors.border}` (#DADADA) for dividers, `{colors.border-strong}` (#808080) for outlined pill buttons.

### Contrast note

Red #FF0000 on white is 4.0:1: fine for 16px prices that are also labeled in text ("特價商品"), not for long text.

## Typography

### Font Family

UNIQLO uses its own proprietary typeface for Latin letters and digits, which cannot be shipped. Replace it with Helvetica or Arial. For Chinese, the Taiwan store does not declare a Chinese face, so the browser's default is used; this file names PingFang TC, Noto Sans TC and Microsoft JhengHei explicitly to get a consistent sans-serif.

### Hierarchy

| Token | Size | Weight | Use |
| --- | --- | --- | --- |
| `{typography.display}` | 36px | 500 | Campaign headlines |
| `{typography.headline}` | 22px | 400 | Page titles ("女裝 特價商品") |
| `{typography.subhead}` | 20px | 300 | Section titles ("精選商品推薦") |
| `{typography.body}` | 16px | 400 | Paragraphs |
| `{typography.price}` | 16px | 400 | Prices |
| `{typography.tab}` | 14px | 400 | Tabs, buttons |
| `{typography.product-name}` | 13px | 400 | Product names, notices |
| `{typography.footer-link}` | 13px | 700 | Footer link blocks |
| `{typography.meta}` | 12px | 400 | Gender and size range, ratings |

### Principles

- Weight stays at 300 to 500 for headings. Bold is only used in the footer link blocks.
- Prices are not bold; the red color alone marks a sale.
- Product names include the item number: `保暖彈性長褲 487182`.

### CJK Font Stacks

Traditional Chinese for this measurement; follow [typography/zh-tw.md](../../typography/zh-tw.md). For the Japanese store, follow [typography/ja.md](../../typography/ja.md).

### Note on Font Substitutes

Use Helvetica, Arial or Inter in place of the proprietary Latin face.

## Layout

### Spacing System

16px page margins, very small (about 4px) gaps between product tiles, 24 to 40px between sections.

### Grid & Container

- **Top:** black notice bar, then a white header with the red logo square, search, account, cart and menu icons.
- **Tabs:** a horizontal row of category tabs with a black underline on the active one.
- **Product list:** carousels and two-column grids of 3:4 product tiles.
- **Footer:** stacked gray link blocks with bold labels.

### Desktop Layout

Measured at 1280px on the desktop store (www.uniqlo.com/tw/zh_TW/):

- **Header:** 64px, transparent over a full-bleed hero photo: the red logo square, WOMEN / MEN / KIDS / BABY at 17px/400, a white pill search field (請輸入關鍵字), then wish list, account, cart and menu icons.
- **Hero and feature banners:** full-width photos with light-weight white titles (32px/300, 48px line height) and 17px/300 copy, aligned to a 1063px container. A featured price is 36px/400 in #EE0000 with a 13px/300 red note such as `截至 12/31 限定價格`.
- **Product sections:** a 1176px container. `商品分類` at 20px/300, then a six-column category grid (176px tiles, 24px gaps, 13px labels).
- **Product grid:** four columns separated by 1px gaps; sale prices at 20px/700 in #FF0000 with the original price at 12px in #6A6A6A.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Products are packed tightly; space is spent around page titles and between sections.

## Elevation & Depth

Flat. The only overlay is the 80% black modal scrim.

## Shapes

- Square corners on photos and tiles.
- Fully rounded pills for the few outlined buttons ("查看所有商品分類").
- 16px corners on a small number of promo cards.

## Motion & Micro-interaction

Not measured. Carousels scroll natively; hero banners may autoplay video with a visible pause control.

## Voice & Content Strategy

- **Tone:** clear and helpful, product-first: "多變溫差穿搭推薦", "精選商品推薦".
- **Product names** state the item plainly with its number.
- **Labels:** "特價商品", "期間限定", "指定店舖販售".
- **Prices:** `NT$1,290`.

## Components

### Product Tile

`product-image` (3:4, gray background, square corners), then `product-meta` ("女裝, XS-3XL"), `product-name`, `price` or `price-sale`, a `sale-label`, and a `rating` with star and count ("4.7 (12)").

### Tabs

`tab` and `tab-active`: 14px labels, black text and black underline when active, gray when not.

### Pill Button

`button-pill`: 52px tall, white, thin gray border, black 14px label, fully rounded.

### Notice Bar

`notice-bar`: black, white 13px text, a close icon on the left and a chevron on the right.

## Do's and Don'ts

- Do keep red for sale prices and the brand mark only.
- Do set headings light (300 to 400).
- Do use tall 3:4 photos on pale gray with square corners.
- Don't bold prices.
- Don't use UNIQLO's logo, proprietary font or photography.

## Responsive Behavior

### Breakpoints

The Taiwan store redirects phones to a dedicated mobile site (m.uniqlo.com). The desktop store is described under Desktop Layout.

### Touch Targets

Tabs are 44px tall, pill buttons 52px.

### Collapsing Strategy

Gender categories (WOMEN, MEN, KIDS, BABY) become a top tab row; everything else moves into the menu.

## Agent Prompt Guide

### Quick Reference

- Main text: `{colors.ink}` #000000
- Secondary text: `{colors.sub}` #6A6A6A
- Page or main surface: `{colors.canvas}` #FFFFFF
- Other roles: `{colors.red}` #FF0000, `{colors.red-alt}` #EE0000, `{colors.ink-soft}` #1B1B1B, `{colors.muted}` #767676, `{colors.surface}` #F4F4F4
- Font: PingFang TC; see Typography for the full stack and any free substitute.
- Corners: none 0px, sm 4px, lg 16px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML sale listing for a fictional apparel store: notice bar, header icons, category tabs, page and section titles, two product tiles with size range, name with item number, sale price, sale label and rating, and a pill button. Use emoji for product photos. Follow DESIGN.md."
- Desktop page: "Build a single mobile HTML sale listing for a fictional apparel store: notice bar, header icons, category tabs, page and section titles, two product tiles with size range, name with item number, sale price, sale label and rating, and a pill button. Use emoji for product photos. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out UNIQLO's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-16 from UNIQLO Taiwan's mobile store (m.uniqlo.com/tw) home and sale listing pages in a 375px mobile viewport, from computed styles. The cookie banner was left unanswered.
- Desktop layout measured on 2026-12-18 from www.uniqlo.com/tw/zh_TW/ at a 1280px viewport. The cookie banner was left unanswered.

## Known Gaps

- Product detail, cart and checkout were not measured.
- Hero video controls and the motion note are observations, not measurements.
