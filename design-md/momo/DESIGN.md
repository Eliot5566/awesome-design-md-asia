---
version: alpha
name: momo-design-analysis
description: Taiwan's high-volume online department store on the phone. A white page split by light gray bands, dark-gray Traditional Chinese text, and one vivid magenta (#D62872) that carries the search outline, the active tab, sale prices and the selected bottom-bar item. The screen is busy on purpose, with a magenta-outlined pill search with a trending keyword, a horizontally scrolling channel tab row in 17px semibold, promo tiles with colored headers, round category shortcuts, and product cards whose sale price is the biggest, boldest text on the card, with the original price struck through in gray beside it. Corners are 8px on cards and fully round on the search pill and badges.

colors:
  primary: "#D62872"
  on-primary: "#FFFFFF"
  sale-red: "#EA3323"
  primary-tint: "#FCE9E9"
  ink: "#404040"
  sub: "#666666"
  muted: "#999999"
  muted-soft: "#888888"
  canvas: "#FFFFFF"
  band: "#F2F2F2"
  surface: "#F3F4F6"
  surface-soft: "#FAFAFA"
  hairline: "#EDEDED"
  border: "#BDBDBD"
  scrim: "rgba(0, 0, 0, 0.4)"

typography:
  tab:
    fontFamily: "'Microsoft JhengHei', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 17px
    fontWeight: 600
    lineHeight: 1.5
  section-title:
    fontFamily: "'Microsoft JhengHei', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 17px
    fontWeight: 600
    lineHeight: 1.5
  price-sale:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'PingFang TC', 'Microsoft JhengHei', 'Noto Sans TC', sans-serif"
    fontSize: 21px
    fontWeight: 700
    lineHeight: 1.25
  body:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'PingFang TC', 'Microsoft JhengHei', 'Noto Sans TC', sans-serif"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.33
  badge-label:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'PingFang TC', 'Microsoft JhengHei', 'Noto Sans TC', sans-serif"
    fontSize: 15px
    fontWeight: 700
    lineHeight: 1
  promo-label:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'PingFang TC', 'Microsoft JhengHei', 'Noto Sans TC', sans-serif"
    fontSize: 13px
    fontWeight: 500
    lineHeight: 1.25
  price-original:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'PingFang TC', 'Microsoft JhengHei', 'Noto Sans TC', sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.5
  meta:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'PingFang TC', 'Microsoft JhengHei', 'Noto Sans TC', sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.5
  tab-bar-label:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'PingFang TC', 'Microsoft JhengHei', 'Noto Sans TC', sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.33
  search:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'PingFang TC', 'Microsoft JhengHei', 'Noto Sans TC', sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5

rounded:
  xs: 3px
  sm: 4px
  md: 8px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  band: 8px
  page-margin: 12px

components:
  search-pill:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.muted}"
    typography: "{typography.search}"
    rounded: "{rounded.full}"
    height: 36px
    padding: 0 16px
  trend-badge:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.xs}"
  channel-tab:
    textColor: "{colors.ink}"
    typography: "{typography.tab}"
  channel-tab-active:
    textColor: "{colors.primary}"
    typography: "{typography.tab}"
  section-title:
    textColor: "{colors.ink}"
    typography: "{typography.section-title}"
  see-more:
    textColor: "{colors.muted}"
    typography: "{typography.meta}"
  product-card:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
  product-name:
    textColor: "{colors.ink}"
    typography: "{typography.body}"
  price-sale:
    textColor: "{colors.primary}"
    typography: "{typography.price-sale}"
  price-original:
    textColor: "{colors.muted}"
    typography: "{typography.price-original}"
  promo-label:
    textColor: "{colors.primary}"
    typography: "{typography.promo-label}"
  promo-tile:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.md}"
  tile-header-badge:
    backgroundColor: "{colors.sale-red}"
    textColor: "{colors.on-primary}"
    typography: "{typography.badge-label}"
    rounded: "{rounded.sm}"
  coupon-strip:
    backgroundColor: "{colors.primary-tint}"
    textColor: "{colors.primary}"
    rounded: "{rounded.sm}"
  category-shortcut:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.meta}"
    rounded: "{rounded.full}"
  section-band:
    backgroundColor: "{colors.band}"
  bottom-tab-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.sub}"
    typography: "{typography.tab-bar-label}"
  bottom-tab-active:
    textColor: "{colors.primary}"
  modal-scrim:
    backgroundColor: "{colors.scrim}"
  helper-text:
    textColor: "{colors.muted-soft}"
---

# momo-inspired design analysis

> Unofficial design analysis written from momo's public mobile website. Not affiliated with, endorsed by, or provided by momo.com Inc. No logos, mascots, product photos or other assets are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

momo (momo購物網) is one of Taiwan's largest online retailers, and its mobile site looks like a Taiwanese department-store flyer turned into an app:

- **Magenta is the store.** One vivid magenta (`{colors.primary}`, #D62872) outlines the search, marks the active tab and bottom-bar item, and colors every sale price.
- **Price is the headline.** On a product card the sale price is set at 21px bold magenta, larger than the product name, with the original price struck through in 13px gray.
- **Dense on purpose.** Channel tabs (首頁, 限時搶購, 直播, mo店+ ...), promo tiles, coupon strips, round category shortcuts and product carousels stack one after another. Gray 8px bands separate them.
- **Chinese-first fonts.** Navigation text puts Microsoft JhengHei first in the stack, a common Taiwanese pattern that guarantees the Windows Traditional Chinese face on desktop.

Use this file for Taiwanese e-commerce, deal pages, coupon centers and shopping homepages.

## Colors

### Brand & Accent

- **momo Magenta (`{colors.primary}`, #D62872):** search outline, active tab, sale prices, promo text, selected bottom-bar item, primary buttons.
- **Sale red (`{colors.sale-red}`, #EA3323):** small badges on promo tiles such as "今日限定". Never next to a magenta price on the same card.
- **Pink tint (`{colors.primary-tint}`, #FCE9E9):** coupon strips and soft highlight areas.

### Surface

- **Canvas (`{colors.canvas}`):** page and cards.
- **Band (`{colors.band}`, #F2F2F2):** 8px separators between sections.
- **Surface (`{colors.surface}`, #F3F4F6) and Surface soft (`{colors.surface-soft}`, #FAFAFA):** promo tiles and category shortcuts.

### Text

- **Ink (`{colors.ink}`, #404040):** product names, section titles, inactive tabs. momo uses a softer dark gray instead of black.
- **Sub (`{colors.sub}`, #666666):** bottom-bar labels.
- **Muted (`{colors.muted}`, #999999):** original prices, "看更多" links, metadata. At 2.8:1 on white it is only acceptable because struck-through original prices are deliberately de-emphasized.

### Hairlines & Borders

- **Hairline (`{colors.hairline}`, #EDEDED)** for dividers; **Border (`{colors.border}`, #BDBDBD)** for outlined controls.

### Contrast note

White on #D62872 measures about 4.8:1, which passes WCAG AA for normal text. Magenta prices on white pass too. The gray `{colors.muted}` fails for body text; use it only for struck-through prices and small "see more" links, and use `{colors.sub}` for anything people must read.

## Typography

### Font Family

System fonts only. Navigation uses a stack that starts with Microsoft JhengHei; the rest of the page starts with the platform UI font and falls back to PingFang TC or Microsoft JhengHei for Chinese. Noto Sans TC is added here as the open fallback.

### Hierarchy

| Token | Size | Weight | Use |
| --- | --- | --- | --- |
| `{typography.price-sale}` | 21px | 700 | Sale price on product cards |
| `{typography.tab}` | 17px | 600 | Channel tabs |
| `{typography.section-title}` | 17px | 600 | Section headings ("官方旗艦名店") |
| `{typography.search}` | 16px | 400 | Search placeholder |
| `{typography.body}` | 15px | 400 | Product names |
| `{typography.badge-label}` | 15px | 700 | White labels on colored tile headers |
| `{typography.promo-label}` | 13px | 500 | Magenta promo lines ("最高折$1200") |
| `{typography.price-original}` | 13px | 400 | Struck-through original price |
| `{typography.meta}` | 13px | 400 | Metadata, "看更多" |
| `{typography.tab-bar-label}` | 12px | 400 | Bottom-bar labels |

### Principles

- The sale price outranks the product name. Never set the name larger or bolder than the price.
- Prices use the `$` sign with thousand separators and no space: `$3,660`. The original price is struck through (`text-decoration: line-through`) and placed after or under the sale price.
- Product names are clamped to two lines.

### CJK Font Stacks

Traditional Chinese only. Set `lang="zh-Hant-TW"` and follow [typography/zh-tw.md](../../typography/zh-tw.md), with one deliberate exception: momo's product names are dense and follow merchant copy, so line height stays at about 1.33.

### Line Breaking & Punctuation

Product and promo copy freely mixes brackets, brand names in Latin script and numbers: `【Angel LaLa 天使娜拉】`, `88折`, `最高折$1200`. Keep merchant copy as written; use full-width 【】 for brand prefixes in your own sample content.

### Note on Font Substitutes

All faces are system or free fonts. No substitution needed.

## Layout

### Spacing System

4px base. Content sits 12px from the screen edges; sections are separated by 8px gray bands.

### Grid & Container

From top to bottom on the mobile home page:

1. An app-download banner (dismissible).
2. Header: menu icon, a small campaign mark, the magenta-outlined search pill with a trending keyword and a "新趨勢" badge, then history and customer-service icons.
3. Channel tabs in a horizontal scroller with a chevron to expand.
4. A notice strip, then a row of promo tiles with colored headers ("今日特賣", "今日限定").
5. Brand rows ("官方旗艦名店" with "看更多 >"), product carousels and a row of round category shortcuts (領券, 秒殺, 簽到, 分次配).
6. A fixed bottom tab bar: 首頁, 逛逛, 追蹤清單, 購物車, 會員中心.

### Desktop Layout

Measured at 1280px on the desktop home page:

- **Container:** 1204px, centered.
- **Header:** a 40px utility bar (13px links: 登入, 註冊, 會員中心, 訂單查詢, 追蹤清單, 購物車), then a logo row with the search box and three promo tiles on the right, then a category row of 17px/600 links in #404040 with a magenta underline under 首頁.
- **Search on desktop is gray, not magenta:** a 346px field with a 2px #515151 outline, pill-rounded on the left, joined to an 82 x 36px #515151 button with a white 15px/600 `搜尋` label. Trending keywords sit under it in magenta.
- **Hero:** large photo banners side by side, plus a boxed "今日大牌" panel with a 3px magenta border.
- **Product carousels:** cards 188px wide with 12px gaps; a 188px square photo with no radius, a one-line 13px tagline in #DD2222, a two-line 15px name in #404040, then the price as `$` at 13px plus the number at 19px/700 in #DB2777 and the original price at 13px in #B3B3B3.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Minimal. Every band carries content; separation comes from the gray bands and tile backgrounds rather than empty space.

## Elevation & Depth

Mostly flat. Floating elements (the customer-service button, the expanded tab menu) use soft layered shadows such as `0 10px 15px -3px rgba(0,0,0,0.1), 0 4px 6px -4px rgba(0,0,0,0.1)`. Modals sit on a 40% black scrim.

## Shapes

- 8px on product cards and promo tiles.
- Fully round on the search pill, category shortcuts and the floating help button.
- 3 to 4px on small badges.

## Motion & Micro-interaction

Not measured. Banners and carousels scroll horizontally; keep autoplay off when `prefers-reduced-motion` is set.

## Voice & Content Strategy

- **Tone:** urgent and promotional, in short phrases: `限時搶購`, `今日限定`, `神券限搶`, `超取290免運`.
- **Numbers do the selling:** discounts as `88折`, cashback as `最高回饋58%`, amounts with `$` and no space (`最高折$1200`).
- **Labels:** two to four characters for navigation (`首頁`, `逛逛`, `購物車`).
- **Links:** `看更多 >` at the end of section headings.

## Components

### Search Pill

`search-pill`: white, 1px magenta border, 36px tall, fully rounded, gray placeholder text showing a trending query, with a small magenta `trend-badge` ("新趨勢") inside on the right.

### Channel Tabs

`channel-tab`: 17px/600 dark gray labels in a horizontal scroller; the active tab is magenta with a magenta underline.

### Promo Tile

`promo-tile`: a light gray tile with a colored header label (`tile-header-badge`) at the top, a product image, and one or two magenta promo lines.

### Product Card

`product-card` (8px radius): square product image, two-line `product-name`, then `price-sale` in magenta 21px/700 with `price-original` struck through in gray.

### Category Shortcuts

`category-shortcut`: a row of round light-gray buttons with a line icon and a two-character label under each.

### Bottom Tab Bar

White bar with five line icons and 12px labels; the active item turns magenta.

## Do's and Don'ts

- Do make the sale price the strongest element on a product card.
- Do separate sections with 8px gray bands.
- Do keep magenta for prices, the active state and the main action.
- Don't put the sale red and the magenta side by side in the same component.
- Don't use the gray #999999 for anything people must read.
- Don't use momo's logo, mascot or campaign artwork.

## Responsive Behavior

### Breakpoints

Phones get the mobile site (measured at 375px). The desktop site is a separate layout, described under Desktop Layout (measured at 1280px).

### Touch Targets

The search pill is 36px tall; tabs about 37px. Pad icon buttons to at least 44px.

### Collapsing Strategy

Channel tabs scroll horizontally and expand into a full menu from the chevron.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #D62872
- Main text: `{colors.ink}` #404040
- Secondary text: `{colors.sub}` #666666
- Page or main surface: `{colors.canvas}` #FFFFFF
- Other roles: `{colors.sale-red}` #EA3323, `{colors.primary-tint}` #FCE9E9, `{colors.muted}` #999999, `{colors.muted-soft}` #888888, `{colors.band}` #F2F2F2
- Font: PingFang TC; see Typography for the full stack and any free substitute.
- Corners: xs 3px, sm 4px, md 8px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional Taiwanese shopping app home: search with a trending keyword, channel tabs, three promo tiles, round category shortcuts and two product cards with sale and original prices in NT dollars. Use emoji for product images. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional Taiwanese shopping app home: search with a trending keyword, channel tabs, three promo tiles, round category shortcuts and two product cards with sale and original prices in NT dollars. Use emoji for product images. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out momo's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-16 from the momo mobile website (momoshop.com.tw, mobile viewport at 375px) from computed styles. An app-download prompt was dismissed with "繼續使用網頁版" before measuring.
- No momo brand guideline was used.
- Desktop layout measured on 2026-12-18 from www.momoshop.com.tw/main/Main.jsp at a 1280px viewport. A promotional pop-up was closed first.

## Known Gaps

- Product detail, cart and checkout pages were not measured.
- The site sets almost no design tokens as CSS variables, so the color roles above are inferred from where each color was used.
- Dark mode was not measured.
