---
version: alpha
name: Musinsa-design-analysis
description: Korea's biggest fashion platform, as its global store shows it. A black-and-white fashion-editorial look, with a near-black ink (#0A0F18), photography doing the color, editorial serif section titles over a clean geometric sans, and 4px corners on everything. Prices stack a gray struck-through original, a bold discount percent and a deep red sale price (#B83128). Bright red (#FF0000) is kept for small campaign labels and the app button, and a red coupon tag (#FA2A2D) sits on product photos.

colors:
  primary: "#0A0F18"
  on-primary: "#FFFFFF"
  ink: "#0A0F18"
  sub: "#626972"
  strike: "#7A808B"
  muted: "#98A2B3"
  sale: "#B83128"
  campaign: "#FF0000"
  coupon: "#FA2A2D"
  surface: "#F5F6F7"
  footer: "#F9FAFB"
  border: "#E0E0E0"
  hairline: "#EBEBEB"
  toast: "#2A2A2A"
  canvas: "#FFFFFF"

typography:
  display:
    fontFamily: "'Source Serif 4', Georgia, 'Times New Roman', serif"
    fontSize: 36px
    fontWeight: 500
    lineHeight: 1.17
  section-title:
    fontFamily: "'Source Serif 4', Georgia, 'Times New Roman', serif"
    fontSize: 24px
    fontWeight: 500
    lineHeight: 1.25
  nav:
    fontFamily: "Figtree, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Pretendard, 'Noto Sans TC', sans-serif"
    fontSize: 15px
    fontWeight: 700
    lineHeight: 1.4
  button:
    fontFamily: "Figtree, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Pretendard, 'Noto Sans TC', sans-serif"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.375
  price:
    fontFamily: "Figtree, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Pretendard, 'Noto Sans TC', sans-serif"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.43
  body:
    fontFamily: "Figtree, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Pretendard, 'Noto Sans TC', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.43
  brand-name:
    fontFamily: "Figtree, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Pretendard, 'Noto Sans TC', sans-serif"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 1.33
  product-name:
    fontFamily: "Figtree, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Pretendard, 'Noto Sans TC', sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.33
  label:
    fontFamily: "Figtree, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Pretendard, 'Noto Sans TC', sans-serif"
    fontSize: 10px
    fontWeight: 600
    lineHeight: 1.1

rounded:
  xs: 2px
  sm: 4px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 20px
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
    height: 48px
  button-outline:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    height: 44px
  button-app:
    backgroundColor: "{colors.campaign}"
    textColor: "{colors.on-primary}"
    typography: "{typography.brand-name}"
    rounded: "{rounded.sm}"
    height: 30px
  search-field:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.muted}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    height: 38px
  tab:
    textColor: "{colors.sub}"
    typography: "{typography.nav}"
  tab-active:
    textColor: "{colors.ink}"
    typography: "{typography.nav}"
  campaign-label:
    textColor: "{colors.campaign}"
    typography: "{typography.label}"
  notice-strip:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
  section-title:
    textColor: "{colors.ink}"
    typography: "{typography.section-title}"
  shortcut-chip:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    height: 38px
  product-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xs}"
  brand-name:
    textColor: "{colors.ink}"
    typography: "{typography.brand-name}"
  product-name:
    textColor: "{colors.ink}"
    typography: "{typography.product-name}"
  price-original:
    textColor: "{colors.strike}"
    typography: "{typography.body}"
  price-sale:
    textColor: "{colors.sale}"
    typography: "{typography.price}"
  coupon-tag:
    backgroundColor: "{colors.coupon}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label}"
  cart-badge:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.full}"
  bottom-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.muted}"
  toast:
    backgroundColor: "{colors.toast}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.sm}"
  footer:
    backgroundColor: "{colors.footer}"
    textColor: "{colors.ink}"
  divider:
    backgroundColor: "{colors.hairline}"
  outline:
    backgroundColor: "{colors.border}"
---

# Musinsa-inspired design analysis

> Unofficial design analysis written from Musinsa's public global store (global.musinsa.com, Taiwan region). Not affiliated with, endorsed by, or provided by Musinsa Co., Ltd. No logos, product photos, model photos or brand artwork are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

Musinsa started as a Korean streetwear community and is now the country's largest fashion platform. Its global store looks like a fashion magazine with a checkout attached:

- **Black, white and photos.** The interface is a near-black ink (#0A0F18) on white. Campaign photography carries almost all of the color.
- **Serif headlines, sans everything else.** Section titles and banner headlines use an editorial serif (`Time-Limited Deals`, `BRAND DAY Picks`); navigation, product names and prices use a geometric sans.
- **4px corners on everything.** Buttons, chips, the search field and toasts are 4px. Nothing is pill-shaped except the cart count.
- **Three-part prices.** Gray struck original (`NT$4,176`), the discount in bold ink (`25%`), then the sale price in deep red (`NT$3,132`).
- **Red only for promotions.** Bright red labels sit above nav items (`UP TO 80%`), red coupon tags sit on product photos, and the "Go to App" button is red.

Use this file for fashion stores, streetwear and lifestyle commerce, lookbooks and brand campaign pages.

## Colors

### Ink and grays

- **Ink (`{colors.ink}`, #0A0F18):** text, the primary button, the active tab underline and the cart badge.
- **Sub (`{colors.sub}`, #626972):** inactive tabs. 5.6:1 on white.
- **Strike (`{colors.strike}`, #7A808B):** the original price, struck through. 4.0:1, under AA for 14px text; it is paired with the sale price, which carries the information.
- **Muted (`{colors.muted}`, #98A2B3):** search placeholder and inactive bottom-nav labels. 2.6:1 on white and 2.4:1 on the search field, well below AA; use it only next to an icon or for placeholder text.

### Promotion reds

- **Sale (`{colors.sale}`, #B83128):** sale prices. 6.0:1 on white.
- **Campaign (`{colors.campaign}`, #FF0000):** small labels above nav items and the "Go to App" button. White on it is 4.0:1, so it passes only for large or bold text; the site uses it at 12px semibold on the button, which is below AA.
- **Coupon (`{colors.coupon}`, #FA2A2D):** coupon tags on product photos (`30% Coupon`, 9px white). White on it is 3.9:1, below AA at that size. Keep the coupon text short and repeat it in the product details.

### Surfaces

- **Canvas (`{colors.canvas}`):** pages and cards.
- **Surface (`{colors.surface}`, #F5F6F7):** the search field and the notice strip under the header (`Free shipping on orders TWD 3,190+`).
- **Footer (`{colors.footer}`, #F9FAFB).**
- **Toast (`{colors.toast}`, #2A2A2A):** sign-up prompt at the bottom of the screen.
- **Borders:** #E0E0E0 on shortcut chips; #EBEBEB on hairlines.

## Typography

### Font Family

The store uses **Proxima Nova** (a commercial geometric sans) for all interface text and **Suisse Works** (a commercial serif) for headlines. Neither is free. This file substitutes:

- **Figtree** (SIL OFL) for Proxima Nova: similar geometric shapes and widths.
- **Source Serif 4** (SIL OFL) for Suisse Works.

If you have licenses for the originals, put them first in the stacks.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.display}` | 36px | 500 | 1.17 | Desktop section titles (serif) |
| `{typography.section-title}` | 24px | 500 | 1.25 | Phone section titles, banner headlines (serif) |
| `{typography.nav}` | 15px | 700 (active) / 400 | 1.4 | Top tabs; desktop nav is all 700 and uppercase |
| `{typography.button}` | 16px | 700 | 1.375 | Primary buttons |
| `{typography.price}` | 14px | 600 | 1.43 | Sale price and discount percent |
| `{typography.body}` | 14px | 400 | 1.43 | Body, original price, chips |
| `{typography.brand-name}` | 12px | 600 | 1.33 | Brand name on product cards, uppercase |
| `{typography.product-name}` | 12px | 400 | 1.33 | Product name, two lines max |
| `{typography.label}` | 10px | 600 | 1.1 | Labels above nav items, coupon tags (9px on tags) |

### Principles

- The serif is for headlines only, never for prices or buttons.
- Brand names are uppercase and semibold; product names are regular and can be long (`[BIMDEO X HAENA] Cheek ...`), clamped to two lines.
- Nav items are uppercase (`FASHION`, `BEAUTY`, `SALE`) with hashtags for campaigns (`#K-Fashion Tour`).

### CJK Font Stacks

The global store is written in English even in the Taiwan region. If you localize it, put Pretendard (Korean) or Noto Sans TC (Traditional Chinese) after the Latin font, as in the stacks above. For Korean, follow [typography/ko.md](../../typography/ko.md); for Taiwan, [typography/zh-tw.md](../../typography/zh-TW.md).

### Line Breaking & Punctuation

- Prices use the currency code prefix with thousands separators: `NT$2,010`.
- The discount is a bare percent (`10%`) placed between the two prices.

## Layout

### Spacing System

4px base. Page margins are 16px on phones (12px in some product rows) and 20px on desktop. Product cards sit 8px apart on phones and 16px apart on desktop.

### Grid & Container

- **Mobile (375px):** a fixed 106px header (app banner row, then search, centered wordmark and cart); a 37px gray notice strip; a row of 44px text tabs with a 2px ink underline under the active one; a hero carousel of 343 x 301px cards with the next card peeking; a row of 140 x 60px shortcut tiles and 38px chips; then sections with a serif title and product rows. Product rows use 106px-wide cards (3:4 photos) that scroll sideways, or a two-column 160px grid. A 50px bottom nav with icons and 11px labels.
- **Tablet and desktop:** see Desktop Layout.

### Desktop Layout

Measured at 1280px on the global store home page:

- **Header row (60px):** a 338 x 38px gray search field on the left (4px radius, 16px placeholder), the wordmark centered, and the region name (`Taiwan Region`, 14px/600) plus wishlist, cart and account icons on the right.
- **Nav row (60px):** `≡ CATEGORY`, a divider, then uppercase links at 15px bold. Some links carry a tiny 12px/600 label above them, red for discounts (`UP TO 80%`) or ink (`30% OFF`).
- **Notice strip:** full-width gray strip with a 16px line of text.
- **Hero carousel:** 403 x 354px cards, 8px apart, with serif headlines at 24px in white over the photo.
- **Sections:** a 36px serif title at the 20px margin, then product grids: six cards across (193 x 351px), four across (298 x 483px) or three across (396px wide), always 16px apart.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Lots of white between sections, tight inside product cards. Photos run edge to edge in their cards with no padding.

## Elevation & Depth

Flat. Only one small element had a shadow (`0 4px 6px rgba(0, 0, 0, 0.06)`). Layers come from the fixed header and the dark toast.

## Shapes

- 4px (`{rounded.sm}`) on buttons, chips, shortcut tiles, the search field and toasts.
- 2px (`{rounded.xs}`) on some product images.
- Fully round only for the cart count badge.
- Coupon tags are square-cornered strips on the bottom-left of the photo.

## Motion & Micro-interaction

Not measured beyond the carousels, which slide sideways. Recommended: keep motion to carousels and tab underlines; honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **English, short, uppercase for navigation:** `NEW MEMBER`, `SALE`, `BEST`, `SNAP`.
- **Offers in numbers:** `UP TO 80%`, `Extra 20% Off`, `First Order｜15% OFF`, `Free shipping on orders TWD 3,190+`.
- **Campaign names as hashtags:** `#K-Fashion Tour`, `#MUSINSA STANDARD`.
- **Section titles in title case:** `Time-Limited Deals`, `BRAND DAY Picks`.

## Components

### Buttons

- **Primary (`button-primary`):** ink fill, white 16px bold label, 48px tall, 4px radius, full width on phones.
- **Outline (`button-outline`):** white with a 1px ink border, 44px, 16px regular (`Shop Now`).
- **App (`button-app`):** red, 30px tall, 12px semibold.

### Tabs

Text tabs, 44px tall. Active: 15px bold ink with a 2px ink underline. Inactive: 15px regular in `{colors.sub}`. Optional 10px label above a tab.

### Product Card

Photo on top (3:4, optional red `coupon-tag` on its bottom-left), then `brand-name`, `product-name` (two lines), then the price line: struck original in `price-original`, bold discount percent in ink, and `price-sale` in red on the next line.

### Shortcut Chips

White, 1px #E0E0E0 border, 4px radius, 38px tall, a small square thumbnail on the left and a 14px label.

## Do's and Don'ts

- Do keep the interface black and white and let photos bring the color.
- Do use the serif only for section titles and banner headlines.
- Do show all three parts of a discounted price in this order: original, percent, sale.
- Don't round corners past 4px or use pill buttons.
- Don't use bright red for anything but promotions.
- Don't use Musinsa's logo, product photos or campaign images.

## Responsive Behavior

### Breakpoints

Measured: 375px (single column, sideways product rows, bottom nav) and 1280px (two header rows, six-across grids). In-between breakpoints are recommendations: three or four product columns from 768px.

### Touch Targets

Tabs are 44px tall and the primary button 48px. Shortcut chips are 38px; give them 44px of hit area.

### Collapsing Strategy

The desktop nav row becomes the sideways tab row, the search field shrinks to an icon, and the account links move to the bottom nav.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #0A0F18
- Main text: `{colors.ink}` #0A0F18
- Secondary text: `{colors.sub}` #626972
- Page or main surface: `{colors.canvas}` #FFFFFF
- Other roles: `{colors.strike}` #7A808B, `{colors.muted}` #98A2B3, `{colors.sale}` #B83128, `{colors.campaign}` #FF0000, `{colors.coupon}` #FA2A2D
- Font: Figtree; see Typography for the full stack and any free substitute.
- Corners: xs 2px, sm 4px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional Korean fashion store's global site: a header with a centered wordmark and cart badge, a gray shipping notice strip, text tabs with a black underline on the active one, a hero card with a serif headline, shortcut chips, a serif "Time-Limited Deals" title and three product cards with brand, name, struck price, discount percent and red sale price, and a bottom nav. Use gradients for photos. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional Korean fashion store's global site: a header with a centered wordmark and cart badge, a gray shipping notice strip, text tabs with a black underline on the active one, a hero card with a serif headline, shortcut chips, a serif "Time-Limited Deals" title and three product cards with brand, name, struck price, discount percent and red sale price, and a bottom nav. Use gradients for photos. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Musinsa's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-19 from computed styles on the logged-out Musinsa global store home page (global.musinsa.com/tw/main/fashion) at 375px and 1280px viewports, light color scheme.
- The Korean domestic site (musinsa.com) redirected to the global store from where the measurement ran, so it was not measured.

## Known Gaps

- The Korean domestic site and app may use a different visual language; this file describes the global store.
- Product detail, cart and checkout pages were not measured.
- Font substitutes are approximations of commercial fonts.
