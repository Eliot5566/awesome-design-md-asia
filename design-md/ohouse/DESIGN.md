---
version: alpha
name: Ohouse-design-analysis
description: Korea's home interior app, half community and half shop. White pages led by large photos of real homes, one bright sky blue (#00A1FF) for the active state and the write button, soft gray shortcut tiles, and product cards with a coral countdown and red discount rates in Pretendard.

colors:
  primary: "#00A1FF"
  primary-text: "#0073B8"
  on-primary: "#FFFFFF"
  ink: "#2F3438"
  shop-ink: "#141414"
  sub: "#828C94"
  sub-text: "#656E75"
  shop-sub: "#8C8C8C"
  sale: "#FF4650"
  sale-text: "#D9202B"
  countdown: "#FF7777"
  skeleton: "#EAEDEF"
  section-gap: "#F7F9FA"
  tile: "#F5F5F5"
  border: "#E0E0E0"
  canvas: "#FFFFFF"

typography:
  hero-title:
    fontFamily: "Pretendard, 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif"
    fontSize: 32px
    fontWeight: 700
    lineHeight: 1.31
  section-title:
    fontFamily: "Pretendard, 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif"
    fontSize: 20px
    fontWeight: 700
    lineHeight: 1.4
  nav:
    fontFamily: "Pretendard, 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif"
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1
  price:
    fontFamily: "Pretendard, 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif"
    fontSize: 17px
    fontWeight: 600
    lineHeight: 1.29
  tab:
    fontFamily: "Pretendard, 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.5
  story:
    fontFamily: "Pretendard, 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
  body:
    fontFamily: "Pretendard, 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.29
  product:
    fontFamily: "Pretendard, 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.38
  brand:
    fontFamily: "Pretendard, 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 1.33
  caption:
    fontFamily: "Pretendard, 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.33
  badge:
    fontFamily: "Pretendard, 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif"
    fontSize: 10px
    fontWeight: 500
    lineHeight: 1.4

rounded:
  sm: 4px
  md: 8px
  tile: 16px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 20px
  section: 32px
  page-margin: 16px

components:
  page:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
  header:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.nav}"
    height: 80px
  search-field:
    backgroundColor: "{colors.tile}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.full}"
    height: 38px
  write-button:
    backgroundColor: "{colors.primary-text}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    height: 40px
  measured-blue:
    backgroundColor: "{colors.primary}"
  nav-link:
    textColor: "{colors.ink}"
    typography: "{typography.nav}"
  nav-link-active:
    textColor: "{colors.primary-text}"
    typography: "{typography.nav}"
  sub-tab:
    textColor: "{colors.ink}"
    typography: "{typography.tab}"
  sub-tab-active:
    textColor: "{colors.primary-text}"
    typography: "{typography.tab}"
  hero-photo:
    backgroundColor: "{colors.skeleton}"
    typography: "{typography.hero-title}"
    rounded: "{rounded.sm}"
  shortcut-tile:
    backgroundColor: "{colors.tile}"
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
    rounded: "{rounded.tile}"
  section-title:
    textColor: "{colors.ink}"
    typography: "{typography.section-title}"
  section-note:
    textColor: "{colors.ink}"
    typography: "{typography.body}"
  see-more:
    textColor: "{colors.primary-text}"
    typography: "{typography.body}"
  photo-card:
    backgroundColor: "{colors.skeleton}"
    typography: "{typography.caption}"
    rounded: "{rounded.sm}"
  product-image:
    backgroundColor: "{colors.tile}"
    rounded: "{rounded.md}"
  countdown-badge:
    backgroundColor: "{colors.countdown}"
    textColor: "{colors.shop-ink}"
    typography: "{typography.caption}"
    rounded: "{rounded.sm}"
    height: 23px
  brand-name:
    textColor: "{colors.shop-ink}"
    typography: "{typography.brand}"
  product-name:
    textColor: "{colors.shop-ink}"
    typography: "{typography.product}"
  review-count:
    textColor: "{colors.sub-text}"
    typography: "{typography.caption}"
  discount-rate:
    textColor: "{colors.sale-text}"
    typography: "{typography.price}"
  price:
    textColor: "{colors.shop-ink}"
    typography: "{typography.price}"
  delivery-note:
    textColor: "{colors.primary-text}"
    typography: "{typography.caption}"
  benefit-tag:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.shop-ink}"
    typography: "{typography.badge}"
    rounded: "{rounded.sm}"
    height: 20px
  section-break:
    backgroundColor: "{colors.section-gap}"
    height: 12px
  tag-outline:
    backgroundColor: "{colors.border}"
  measured-sub:
    textColor: "{colors.sub}"
    typography: "{typography.caption}"
  measured-shop-sub:
    textColor: "{colors.shop-sub}"
    typography: "{typography.caption}"
  measured-sale:
    textColor: "{colors.sale}"
    typography: "{typography.price}"
---

# 오늘의집 (Ohouse)-inspired design analysis

> Unofficial design analysis written from 오늘의집 (Ohouse)'s public website (ohou.se). Not affiliated with, endorsed by, or provided by Bucketplace Co., Ltd.. No logos, home photos, product photos or brand artwork are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

오늘의집 (Ohouse) started as a place to show photos of your home and grew into a furniture shop. The two halves share one page:

- **Photos of real homes lead.** The desktop hero is an 847px wide photo with a title over it, written by a member.
- **One sky blue.** #00A1FF for the active menu, links, the write button and delivery notes.
- **Soft gray tiles.** Ten shortcuts in rounded #F5F5F5 tiles with simple colored icons.
- **The shop has its own ink.** Community text is #2F3438, a blue-gray black; product cards use #141414.
- **Deals are loud in small doses.** A coral countdown on the photo, and a red rate before the price.

Use this file for interior, fashion and lifestyle communities, inspiration feeds with shopping, and furniture stores.

## Colors

### Brand

- **Sky blue (`{colors.primary}`, #00A1FF):** active menu, write button, `더보기`, delivery notes. White on it is 2.7:1, so this file adds **`{colors.primary-text}` (#0073B8)** at 5.0:1 for buttons and small text. Keep #00A1FF for icons and underlines.

### Deals

- **Rate red (`{colors.sale}`, #FF4650):** 3.3:1 on white. **`{colors.sale-text}` (#D9202B)** is an added darker red at 5.0:1.
- **Countdown (`{colors.countdown}`, #FF7777):** the time left on a photo. The site uses white text (2.5:1); this file uses near-black (7.1:1).

### Neutrals

- **Ink (`{colors.ink}`, #2F3438)** and **shop ink (`{colors.shop-ink}`, #141414)**.
- **Sub (`{colors.sub}`, #828C94)** and **shop sub (`{colors.shop-sub}`, #8C8C8C)** are 3.4:1 and 3.3:1. **`{colors.sub-text}` (#656E75)** is an added darker gray at 5.1:1.
- **Skeleton (`{colors.skeleton}`, #EAEDEF)** behind loading photos, **tile (`{colors.tile}`, #F5F5F5)**, and **section break (`{colors.section-gap}`, #F7F9FA)**, a 12px band between sections on phones.

### Dark mode

Checked on 2026-12-26 at desktop width with a dark system setting: the page stays light. This file does not invent a dark palette.

## Typography

### Font Family

**Pretendard** (SIL OFL) as a variable font, then Apple SD Gothic Neo and Malgun Gothic.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.hero-title}` | 32px | 700 | 1.31 | Title over the desktop hero photo |
| `{typography.section-title}` | 20px | 700 | 1.4 | Section titles |
| `{typography.nav}` | 18px | 700 | 1 | Desktop top menu |
| `{typography.price}` | 17px | 600 | 1.29 | Price and discount rate |
| `{typography.tab}` | 16px | 700 | 1.5 | Desktop sub tabs; 14px on phones |
| `{typography.story}` | 16px | 400 | 1.5 | Titles of home stories |
| `{typography.body}` | 14px | 400 | 1.29 | Line under a section title, links |
| `{typography.product}` | 13px | 400 | 1.38 | Product names |
| `{typography.brand}` | 12px | 600 | 1.33 | Brand name on a product |
| `{typography.caption}` | 12px | 400 | 1.33 | Shortcut labels, reviews, delivery |
| `{typography.badge}` | 10px | 500 | 1.4 | Outlined benefit tag |

### Principles

- Menus and section titles are bold; story titles and product names are regular.
- Prices use weight 600 at 17px, one step lighter than the menus.
- White titles over photos need a dark gradient under them.

### CJK Font Stacks

Follow [typography/ko.md](../../typography/ko.md). Set `lang="ko"`.

### Line Breaking & Punctuation

- Use `word-break: keep-all`.
- Clamp product names to two lines on phones and one on desktop, and story titles to two.
- Write a price without `원` on cards if every price on the page is in won; the number alone is the pattern here.

## Layout

### Spacing System

4px base, 16px phone margins, 20px between desktop cards.

### Grid & Container

Measured at 375px on the home page:

- **Header (51px):** menu, centered logo, search and cart icons; then a 40px row of bold 14px tabs with a blue underline.
- **Banner:** 343 x 98px with 8px corners and a counter in the bottom right corner.
- **Shortcuts:** two rows of five, about 50px tiles with 12px labels.
- **Section break:** a 12px #F7F9FA band.
- **Sections:** a 20px title, a 14px note and a chevron at the right, then photo cards 133px wide scrolling sideways, or product rows with a 165px photo on the left and text on the right.

### Desktop Layout

Measured at 1280px:

- **Container:** 1136px, from x 65 to 1201.
- **Promo strip (50px, blue)**, then an 80px header: logo, three 18px menus, a 305 x 38px gray pill search, cart, text links and an 83 x 40px blue `글쓰기` button. Below it, a 52px row of 16px tabs.
- **Hero:** an 847 x 508px photo with a 32px white title and the writer's name, and a 269 x 508px banner beside it, 20px apart.
- **Shortcuts:** ten tiles in one row, about 114px apart.
- **Photo row:** 173 x 230px cards, 20px apart, with a 24px avatar and name over the photo.
- **Products:** four across, 269px square photos with 8px corners.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Generous around photos and titles. Product cards are tight, with 2 to 6px between lines.

## Elevation & Depth

Flat. Only round arrow buttons have a shadow (`0 2px 5px rgba(0, 0, 0, 0.15)`).

## Shapes

- 4px on photos and tags, 8px on banners, buttons and product photos.
- About 16px on shortcut tiles; full pills for search and counters.

## Motion & Micro-interaction

Not measured. Recommended: 150ms color changes and no movement in lists; honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Homes described by their owners:** size, style and what changed.
- **Friendly section titles in question form,** followed by a short note.
- **Delivery stated as a date or cut-off time** in blue.

## Components

### Home Story

`hero-photo` or a photo card with a title in white, a 24px round avatar and the writer's name.

### Product Card

`product-image` with `countdown-badge`, then `brand-name`, `product-name`, `review-count`, `discount-rate` with `price`, `delivery-note` and `benefit-tag`.

### Shortcut

`shortcut-tile` with a two-tone icon and a label under it.

### Header

`nav-link` and `sub-tab` in two levels, `search-field` and `write-button`.

## Do's and Don'ts

- Do lead with photos of lived-in rooms
- Do keep one blue for every active state
- Do put the discount rate before the price
- Don't put product cards above home stories on the community tab
- Don't use the coral or red outside deals
- Don't use 오늘의집's logo or members' photos

## Responsive Behavior

### Breakpoints

Measured: 375px and 1280px. In-between is a recommendation: three products from 768px.

### Touch Targets

Tabs are 40px tall and tiles about 50px. Give the 24px header icons 44px of hit area.

### Collapsing Strategy

The two menu levels become one row of tabs plus a menu icon, the hero becomes a banner, and photo rows scroll sideways.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #00A1FF
- Main text: `{colors.ink}` #2F3438
- Secondary text: `{colors.sub}` #828C94
- Page or main surface: `{colors.canvas}` #FFFFFF
- Other roles: `{colors.primary-text}` #0073B8, `{colors.shop-ink}` #141414, `{colors.sub-text}` #656E75, `{colors.shop-sub}` #8C8C8C, `{colors.sale}` #FF4650
- Font: Pretendard; see Typography for the full stack and any free substitute.
- Corners: sm 4px, md 8px, tile 16px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional Korean home interior app: a header with a centered wordmark, bold text tabs with the active one in blue, a banner with a counter, ten gray shortcut tiles, a "이런 방 찾고 있나요?" row of tall home photos with writer names, and a daily deal with a countdown badge, brand, product name, red discount rate, price and delivery note. Use gradients for photos. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional Korean home interior app: a header with a centered wordmark, bold text tabs with the active one in blue, a banner with a counter, ten gray shortcut tiles, a "이런 방 찾고 있나요?" row of tall home photos with writer names, and a daily deal with a countdown badge, brand, product name, red discount rate, price and delivery note. Use gradients for photos. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Ohouse's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-26 from computed styles on the logged-out ohou.se home page at 375px and 1280px viewports. On phones an app sheet was open and left unanswered.
- Colors marked as added are not from the site.

## Known Gaps

- Product pages, checkout and the write flow were not measured.
- Shortcut tiles are images, so their size and corners were read from screenshots.
