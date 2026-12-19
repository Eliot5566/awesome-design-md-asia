---
version: alpha
name: OliveYoung-design-analysis
description: Korea's leading health and beauty store, as its global site shows it. A clean white catalog with a near-black ink (#131518), square product photos on a faint gray tint, small black rank squares on best-seller lists, and compact cards that stack brand, product name, a gray original price and a coral sale price (#FF514D). Lime green (#5FBE00) marks BEST tags and gift offers, and the primary button is solid near-black with 4px corners.

colors:
  primary: "#131518"
  on-primary: "#FFFFFF"
  ink: "#131518"
  nav: "#141414"
  sub: "#757D86"
  muted: "#99A1A8"
  sale: "#FF514D"
  sale-text: "#C8302E"
  campaign: "#FF7875"
  green: "#5FBE00"
  green-text: "#3C7A00"
  tag-surface: "#F6F7F9"
  placeholder: "#E5E7EA"
  field-border: "#C9CDD2"
  hairline: "#EBEBEB"
  canvas: "#FFFFFF"

typography:
  display:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Hiragino Sans', Roboto, 'Noto Sans KR', 'Noto Sans TC', 'Noto Sans JP', Arial, sans-serif"
    fontSize: 28px
    fontWeight: 700
    lineHeight: 1.29
  section-title:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Hiragino Sans', Roboto, 'Noto Sans KR', 'Noto Sans TC', 'Noto Sans JP', Arial, sans-serif"
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.33
  nav:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Hiragino Sans', Roboto, 'Noto Sans KR', 'Noto Sans TC', 'Noto Sans JP', Arial, sans-serif"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.2
  button:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Hiragino Sans', Roboto, 'Noto Sans KR', 'Noto Sans TC', 'Noto Sans JP', Arial, sans-serif"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.375
  price:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Hiragino Sans', Roboto, 'Noto Sans KR', 'Noto Sans TC', 'Noto Sans JP', Arial, sans-serif"
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.43
  brand:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Hiragino Sans', Roboto, 'Noto Sans KR', 'Noto Sans TC', 'Noto Sans JP', Arial, sans-serif"
    fontSize: 13px
    fontWeight: 700
    lineHeight: 1.38
  product-name:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Hiragino Sans', Roboto, 'Noto Sans KR', 'Noto Sans TC', 'Noto Sans JP', Arial, sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.38
  meta:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Hiragino Sans', Roboto, 'Noto Sans KR', 'Noto Sans TC', 'Noto Sans JP', Arial, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.33
  tag:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Hiragino Sans', Roboto, 'Noto Sans KR', 'Noto Sans TC', 'Noto Sans JP', Arial, sans-serif"
    fontSize: 10px
    fontWeight: 400
    lineHeight: 1.4

rounded:
  xs: 2px
  sm: 4px
  sheet: 18px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  gutter: 25px
  section: 48px
  page-margin: 16px

components:
  page:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    height: 50px
  search-field:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.meta}"
    rounded: "{rounded.sm}"
    height: 36px
  nav-link:
    textColor: "{colors.nav}"
    typography: "{typography.nav}"
  nav-link-campaign:
    textColor: "{colors.campaign}"
    typography: "{typography.nav}"
  tab-inactive:
    textColor: "{colors.sub}"
    typography: "{typography.nav}"
  section-title:
    textColor: "{colors.ink}"
    typography: "{typography.section-title}"
  product-photo:
    backgroundColor: "{colors.tag-surface}"
    rounded: "{rounded.xs}"
  rank-badge:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.meta}"
  brand-name:
    textColor: "{colors.ink}"
    typography: "{typography.brand}"
  product-name:
    textColor: "{colors.ink}"
    typography: "{typography.product-name}"
  price-original:
    textColor: "{colors.muted}"
    typography: "{typography.meta}"
  price-sale:
    textColor: "{colors.sale}"
    typography: "{typography.price}"
  rating:
    textColor: "{colors.sub}"
    typography: "{typography.meta}"
  tag-coupon:
    backgroundColor: "{colors.tag-surface}"
    textColor: "{colors.sale-text}"
    typography: "{typography.tag}"
    rounded: "{rounded.xs}"
  tag-gift:
    backgroundColor: "{colors.tag-surface}"
    textColor: "{colors.green-text}"
    typography: "{typography.tag}"
    rounded: "{rounded.xs}"
  tag-best:
    backgroundColor: "{colors.green}"
    textColor: "{colors.on-primary}"
    typography: "{typography.tag}"
  bottom-sheet:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.sheet}"
  bottom-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.tag}"
  skeleton:
    backgroundColor: "{colors.placeholder}"
  divider:
    backgroundColor: "{colors.hairline}"
  field-outline:
    backgroundColor: "{colors.field-border}"
---

# Olive Young-inspired design analysis

> Unofficial design analysis written from Olive Young's public global store (global.oliveyoung.com). Not affiliated with, endorsed by, or provided by CJ Olive Young. No logos, product photos, K-pop imagery or brand artwork are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

Olive Young is Korea's biggest health and beauty chain, and its global site sells K-beauty to shoppers abroad. The store reads like a well-organized shelf:

- **White, black and product photos.** Near-black ink (#131518) on white. Photos sit on a very faint gray square so white packaging still has an edge.
- **Rank squares.** Best-seller lists put a small black square with a white number (`1`, `2`, `3`) on the photo's top-left corner.
- **Compact cards.** Brand in bold, product name in regular, original price in light gray, sale price in coral, a gray star rating, and small offer tags.
- **Two accent colors.** Coral red (#FF514D) for sale prices and coupons, lime green (#5FBE00) for `BEST` tags and gift-with-purchase offers.
- **Square-ish shapes.** 4px on buttons and fields, 2px on tags, square rank badges.

Use this file for beauty and cosmetics stores, drugstore catalogs and ranking pages.

## Colors

### Ink and grays

- **Ink (`{colors.ink}`, #131518):** text and the primary button.
- **Nav (`{colors.nav}`, #141414):** desktop category links.
- **Sub (`{colors.sub}`, #757D86):** ratings and inactive tabs on phones. 4.2:1 on white, a little under AA for 12px; fine as supporting text next to stars.
- **Muted (`{colors.muted}`, #99A1A8):** original prices. 2.6:1; always pair with the sale price.
- **Tag surface (`{colors.tag-surface}`, #F6F7F9):** offer tag backgrounds; the photo tint is `rgba(0, 0, 0, 0.03)`, which renders close to it.
- **Placeholder (`{colors.placeholder}`, #E5E7EA):** loading blocks. **Field border (`{colors.field-border}`, #C9CDD2)** and **hairline (`{colors.hairline}`, #EBEBEB).**

### Accents

- **Sale coral (`{colors.sale}`, #FF514D):** sale prices. 3.2:1 on white: it meets AA only for large text, and prices are 14px bold. The site relies on it anyway; this file keeps it for the price and adds **sale text (`{colors.sale-text}`, #C8302E)** for small coupon tags that must be read (5.0:1 on the tag gray).
- **Campaign coral (`{colors.campaign}`, #FF7875):** the highlighted brand campaign in the nav (`JUNGSAEMMOOL` when measured). Decorative.
- **Lime green (`{colors.green}`, #5FBE00):** `BEST` tags with white text (2.4:1) and gift offers. The site writes `Gift with Purchase` in this green on #F6F7F9 (2.2:1); this file uses **green text (`{colors.green-text}`, #3C7A00)** for that tag instead (4.9:1).

## Typography

### Font Family

The global store uses system fonts: `-apple-system, BlinkMacSystemFont, "Hiragino Sans", Roboto, NotoSansJP, Arial`. The stack above adds Noto Sans KR and Noto Sans TC so Korean and Traditional Chinese text never falls back to a Japanese font.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.display}` | 28px | 700 | 36px | Desktop section titles (`Best Sellers`) |
| `{typography.section-title}` | 18px | 700 | 24px | Phone section titles |
| `{typography.nav}` | 16px | 700 (400 on phone tabs) | 1.2 | Category nav |
| `{typography.button}` | 16px | 700 | 22px | Primary button |
| `{typography.price}` | 14px | 700 | 20px | Sale price |
| `{typography.brand}` | 13px | 700 | 18px | Brand name |
| `{typography.product-name}` | 13px | 400 | 18px | Product name, two or three lines |
| `{typography.meta}` | 12px | 400 | 16px | Original price, rating, search |
| `{typography.tag}` | 10px | 400 | 14px | Offer tags, nav labels (BEST is 700) |

### Principles

- Brand and product name sit on separate lines: bold brand, regular name.
- Product names often start with an edition in brackets (`[Sam Cake Edition]`); keep it.
- Prices show the currency of the shopper's region (`NT$793`).

### CJK Font Stacks

The global store switches language by region (English, Traditional Chinese, Japanese and others). For Korean follow [typography/ko.md](../../typography/ko.md); for Traditional Chinese, [typography/zh-tw.md](../../typography/zh-tw.md); for Japanese, [typography/ja.md](../../typography/ja.md).

### Line Breaking & Punctuation

Clamp product names to two lines in dense rows and three in ranking lists.

## Layout

### Spacing System

4px base. 16px page margins on phones, 12px between product cards; 25px gutters on desktop.

### Grid & Container

- **Mobile (375px):** a 44px promo banner, a 52px header row (menu, centered wordmark, search, cart), a 44px row of text tabs in gray with the campaign tab in coral; a 375 x 260px hero carousel; sections of 140px product cards that scroll sideways; a 52px bottom nav with icons and 10px labels. Settings and app offers open as bottom sheets with 18px top corners.
- **Tablet and desktop:** see Desktop Layout.

### Desktop Layout

Measured at 1280px on the home page:

- **Header:** the wordmark on the left and a 404 x 36px search field (4px radius, 1px #C9CDD2 border, 14px text), then account and cart icons.
- **Category nav:** bold 16px links (`Best`, `New`, `Sale`, `Brands`, `Skincare`, ...) with the campaign brand in coral first.
- **Hero:** a 1100 x 410px carousel with the next slide peeking, 8px apart.
- **Sections:** 28px bold titles, then five product cards across (220px wide, 25px gutters, about 1200px total), each with a 220px square photo.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Orderly. Cards have no frames, so the gutters and the photo tint separate products.

## Elevation & Depth

Flat. Only overlays (popups, sheets) have a shadow. Bottom sheets slide up over a 50% black scrim.

## Shapes

- 4px (`{rounded.sm}`) on buttons and the search field.
- 2px (`{rounded.xs}`) on offer tags.
- Square rank badges and BEST tags (no rounding).
- 18px top corners on bottom sheets.

## Motion & Micro-interaction

Not measured beyond carousels. Recommended: bottom sheets slide up, carousels slide sideways; honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Short English labels:** `Best Sellers`, `Featured Brands`, `Gift with Purchase`, `Save More with Coupons`.
- **Shipping and savings in one line:** `Free shipping over US$35`.
- **Rankings matter:** numbered best-seller lists are the main content.

## Components

### Product Card

`product-photo` (square, faint tint, optional `rank-badge` or `tag-best`), `brand-name`, `product-name`, `price-original`, `price-sale`, `rating`, then `tag-coupon` and `tag-gift`.

### Primary Button

`button-primary`: near-black, white 16px bold, 4px radius, 50px tall, full width on phones.

### Tabs and Nav

Phone tabs are 16px regular gray, with the current campaign in coral. Desktop nav links are 16px bold near-black.

## Do's and Don'ts

- Do keep cards frameless and let the photo tint define them.
- Do number best-seller lists with square black badges.
- Do use coral only for prices and coupons, and green only for BEST and gifts.
- Don't round buttons past 4px.
- Don't use Olive Young's logo, product photos or K-pop imagery.

## Responsive Behavior

### Breakpoints

Measured: 375px (sideways product rows, bottom nav) and 1280px (five-across grid). In-between breakpoints are recommendations: three cards across from 600px.

### Touch Targets

The primary button is 50px; header icons are 32px, so give them 44px of hit area.

### Collapsing Strategy

The desktop nav becomes the phone tab row, the search field becomes an icon, and grids become sideways rows.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #131518
- Main text: `{colors.ink}` #131518
- Secondary text: `{colors.sub}` #757D86
- Page or main surface: `{colors.canvas}` #FFFFFF
- Other roles: `{colors.nav}` #141414, `{colors.muted}` #99A1A8, `{colors.sale}` #FF514D, `{colors.sale-text}` #C8302E, `{colors.campaign}` #FF7875
- Font: Hiragino Sans; see Typography for the full stack and any free substitute.
- Corners: xs 2px, sm 4px, sheet 18px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional K-beauty store's global site: a promo banner, a header with a centered wordmark, gray text tabs with one coral campaign tab, a hero banner, a "Best Sellers" row of three product cards with black rank squares, brand, name, struck price, coral sale price, rating and offer tags, a shipping strip and a bottom nav. Use gradients for photos. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional K-beauty store's global site: a promo banner, a header with a centered wordmark, gray text tabs with one coral campaign tab, a hero banner, a "Best Sellers" row of three product cards with black rank squares, brand, name, struck price, coral sale price, rating and offer tags, a shipping strip and a bottom nav. Use gradients for photos. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Olive Young's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-19 from computed styles on the logged-out Olive Young global home page (Traditional Chinese region settings, English interface) at 375px and 1280px viewports, light color scheme.
- The Korean domestic site (oliveyoung.co.kr) and app were not measured.

## Known Gaps

- The Korean domestic store has its own design and was not measured.
- Product detail and checkout were not measured.
- Dark mode was not measured.
