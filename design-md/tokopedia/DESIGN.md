---
version: alpha
name: Tokopedia-design-analysis
description: Indonesia's big marketplace. A white, dense, flat product feed in the Open Sauce One typeface, with Tokopedia green (#00AA5B) for sign-in buttons, the active feed tab and the bottom nav. Product cards have no border or shadow, just a square photo with a pink-red discount ribbon, a two-line title, a bold red price, an orange savings hint and a gray rating, sales count and city. Corners are small (4 to 8px) and type is small (10 to 14px) so many products fit on screen.

colors:
  primary: "#00AA5B"
  on-primary: "#FFFFFF"
  ink: "#080808"
  title: "#212121"
  body: "#4D4D4D"
  sub: "#6D7588"
  meta: "#525867"
  price: "#D70C4B"
  discount: "#F94D63"
  discount-fold: "#B31D40"
  price-tint: "#FFF5F6"
  price-border: "#FFB2C2"
  savings: "#FF7F17"
  savings-border: "#FFD9A8"
  search-border: "#363942"
  border: "#E6E9F0"
  field-border: "#CFD5E1"
  dot: "#AAB4C8"
  surface: "#F2F4F7"
  canvas: "#FFFFFF"

typography:
  section-title:
    fontFamily: "'Open Sauce One', 'Nunito Sans', -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 28px
    fontWeight: 800
    lineHeight: 1.18
  sub-title:
    fontFamily: "'Open Sauce One', 'Nunito Sans', -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 20px
    fontWeight: 800
    lineHeight: 1.65
  tab:
    fontFamily: "'Open Sauce One', 'Nunito Sans', -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.29
  tab-active:
    fontFamily: "'Open Sauce One', 'Nunito Sans', -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 14px
    fontWeight: 800
    lineHeight: 1.29
  price:
    fontFamily: "'Open Sauce One', 'Nunito Sans', -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 14px
    fontWeight: 800
    lineHeight: 1.29
  button:
    fontFamily: "'Open Sauce One', 'Nunito Sans', -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 12px
    fontWeight: 800
    lineHeight: 1.15
  product-title:
    fontFamily: "'Open Sauce One', 'Nunito Sans', -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.5
  meta:
    fontFamily: "'Open Sauce One', 'Nunito Sans', -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.33
  badge:
    fontFamily: "'Open Sauce One', 'Nunito Sans', -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 10px
    fontWeight: 800
    lineHeight: 1.2
  hint:
    fontFamily: "'Open Sauce One', 'Nunito Sans', -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 10px
    fontWeight: 400
    lineHeight: 1.6

rounded:
  xs: 4px
  sm: 6px
  md: 8px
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
  page:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    height: 32px
  button-outline:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    height: 32px
  search-field:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.tab}"
    rounded: "{rounded.sm}"
    height: 36px
  feed-tab:
    textColor: "{colors.ink}"
    typography: "{typography.tab}"
  feed-tab-active:
    textColor: "{colors.primary}"
    typography: "{typography.tab-active}"
  section-title:
    textColor: "{colors.ink}"
    typography: "{typography.section-title}"
  product-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.title}"
    rounded: "{rounded.xs}"
  product-title:
    textColor: "{colors.title}"
    typography: "{typography.product-title}"
  product-price:
    textColor: "{colors.price}"
    typography: "{typography.price}"
  price-pill:
    backgroundColor: "{colors.price-tint}"
    textColor: "{colors.discount}"
    typography: "{typography.button}"
    rounded: "{rounded.xs}"
  discount-ribbon:
    backgroundColor: "{colors.discount}"
    textColor: "{colors.on-primary}"
    typography: "{typography.badge}"
  ribbon-fold:
    backgroundColor: "{colors.discount-fold}"
  savings-tag:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.savings}"
    typography: "{typography.hint}"
    rounded: "{rounded.xs}"
  product-meta:
    textColor: "{colors.sub}"
    typography: "{typography.meta}"
  rating-text:
    textColor: "{colors.meta}"
    typography: "{typography.hint}"
  top-strip:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.meta}"
  bottom-nav-active:
    textColor: "{colors.primary}"
    typography: "{typography.hint}"
  divider:
    backgroundColor: "{colors.border}"
  field-outline:
    backgroundColor: "{colors.field-border}"
  search-outline:
    backgroundColor: "{colors.search-border}"
  savings-outline:
    backgroundColor: "{colors.savings-border}"
  price-outline:
    backgroundColor: "{colors.price-border}"
  separator-dot:
    backgroundColor: "{colors.dot}"
---

# Tokopedia-inspired design analysis

> Unofficial design analysis written from Tokopedia's public website (tokopedia.com). Not affiliated with, endorsed by, or provided by Tokopedia or its parent companies. No logos, mascots, product photos or brand artwork are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

Tokopedia is one of Indonesia's largest online marketplaces. Its home page is an endless product feed, built to show as many offers as possible:

- **White and flat.** Product cards have no border, background or shadow. The photo and the price carry each card.
- **Green for account and navigation.** Tokopedia green (#00AA5B) fills `Daftar` (sign up), outlines `Masuk` (sign in), colors the active feed tab (`For You`) and the active bottom-nav item.
- **Pink-red for deals.** A discount ribbon (`51%`) sits on the photo corner with a darker fold underneath; prices are bold red, sometimes in a pale pink pill.
- **Orange for savings hints.** `Hemat s.d 8% Pakai Bonus` (save up to 8% with bonus) in small orange text.
- **Small, dense type.** Titles are 12px, hints 10px, prices 14px extra-bold, all in **Open Sauce One**.

Use this file for marketplace feeds, deal pages and any catalog where density matters more than whitespace.

## Colors

### Brand

- **Tokopedia green (`{colors.primary}`, #00AA5B):** sign-up fill, sign-in outline, active tab and nav. White text on it is 3.0:1, which meets WCAG AA only for large text (24px, or about 19px bold). The site uses 12px extra-bold on desktop buttons and 14px on phones, both below AA. If you need AA, darken the fill (for example #008247, 4.9:1) or use the outline style.

### Deal colors

- **Price red (`{colors.price}`, #D70C4B):** prices in the phone feed. 5.2:1 on white.
- **Discount pink-red (`{colors.discount}`, #F94D63):** discount ribbons and desktop prices inside the pink pill (`{colors.price-tint}` #FFF5F6 with a #FFB2C2 border). The pill text is 3.1:1, under AA for 12px; prefer `{colors.price}` for price text.
- **Ribbon fold (`{colors.discount-fold}`, #B31D40):** the small dark triangle under the ribbon.
- **Savings orange (`{colors.savings}`, #FF7F17):** savings hints, with a #FFD9A8 outline on phones. 2.5:1 on white, so it is a hint, not information people must read; repeat savings in the cart.

### Neutrals

- **Ink (`{colors.ink}`, #080808):** headings, tab labels.
- **Title (`{colors.title}`, #212121):** product titles.
- **Body (`{colors.body}`, #4D4D4D):** most other text; the site writes it as `rgba(0, 0, 0, 0.7)`.
- **Sub (`{colors.sub}`, #6D7588):** rating, sales count and city on desktop. 4.6:1.
- **Meta (`{colors.meta}`, #525867):** rating text on phones.
- **Surface (`{colors.surface}`, #F2F4F7):** strips and placeholders. **Border (`{colors.border}`, #E6E9F0)** and **field border (`{colors.field-border}`, #CFD5E1).**
- **Search border (`{colors.search-border}`, #363942):** the phone search box has a dark 1px outline.

## Typography

### Font Family

**Open Sauce One** (SIL OFL), with Nunito Sans as the fallback. Both are free; bundle Open Sauce One for the same look.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.section-title}` | 28px | 800 | 33px | Desktop section titles (`Kategori Populer`) |
| `{typography.sub-title}` | 20px | 800 | 33px | Secondary section titles |
| `{typography.tab}` / `{typography.tab-active}` | 14px | 400 / 800 | 18px | Category and feed tabs |
| `{typography.price}` | 14px | 800 | 18px | Prices; `Rp` is 10px/800 before the number on phones |
| `{typography.button}` | 12px | 800 | 1.15 | Buttons, price pill |
| `{typography.product-title}` | 12px | 400 | 18px | Product titles, two lines max |
| `{typography.meta}` | 12px | 400 | 16px | Rating, sales, city |
| `{typography.badge}` | 10px | 800 | 12px | Discount ribbon |
| `{typography.hint}` | 10px | 400 | 16px | Savings hint, phone rating, nav labels |

### Principles

- Extra-bold (800) is the only heavy weight. Use it for prices, tabs that are active, section titles and buttons.
- Prices use Indonesian formatting: `Rp195.890` (dot for thousands, no space).
- Sales counts are abbreviated: `3rb+ terjual` (3 thousand+ sold).

### CJK Font Stacks

Not applicable; Tokopedia is in Indonesian (Latin script). Follow [typography/id.md](../../typography/id.md).

### Line Breaking & Punctuation

- Product titles clamp to two lines with an ellipsis and keep the seller's capitalization.
- Rating and sales are joined with a small gray dot: `5.0 • 3rb+ terjual`.

## Layout

### Spacing System

4px base. 12px page margins on phones; about 1208px content width on desktop.

### Grid & Container

- **Mobile (375px):** a search box (243 x 36px, 6px radius, dark outline) with `Cari`; a greeting row (`Hai, Topper!`) with a green `Masuk` button (100 x 32px); a row of shortcut icons with 10px labels; feed tabs; a two-column masonry of 168px product cards; a white bottom nav with green active item.
- **Tablet and desktop:** see Desktop Layout.

### Desktop Layout

Measured at 1280px on the home page:

- **Top strip (31px):** a 12px promo line on the left (`Gratis Ongkir + Banyak Promo`), small gray links on the right.
- **Header:** the logo, `Kategori`, a 608 x 36px search field, the cart icon, an outlined `Masuk` (74 x 32px) and a filled green `Daftar` (69 x 32px), and the delivery location under them (`Dikirim ke Jakarta Pusat`).
- **Sections:** promo carousel, `Kategori Populer` at 28px extra-bold, top-up tiles.
- **Product feed:** a sticky row of category tabs, then six products across (204px columns, 188px cards with 188px square photos, 4px radius).

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Dense. Cards have no padding and sit close together; whitespace comes only from the gaps between columns.

## Elevation & Depth

Flat. The feed has no shadows; a soft `0 1px 6px rgba(0, 0, 0, 0.12)` appears only on a few floating controls.

## Shapes

- 4px (`{rounded.xs}`) on product photos (desktop), savings tags and price pills.
- 6px (`{rounded.sm}`) on the phone search box and the top corners of phone photos.
- 8px (`{rounded.md}`) on buttons.
- The discount ribbon is rounded on one side (`8px 12px 12px 0`) with a square fold under it.

## Motion & Micro-interaction

Not measured. Recommended: quick fades for carousels and tab changes; honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Casual Indonesian:** `Hai, Topper!`, `Cari di Tokopedia`, `Lihat Semua`.
- **Benefits up front:** `Gratis Ongkir` (free shipping), `Bisa COD` (cash on delivery), `Pembeli Baru` (new buyer).
- **Numbers as social proof:** `5.0 • 10rb+ terjual`, then the seller's city (`Kab. Tangerang`).

## Components

### Buttons

- **Primary (`button-primary`):** green fill, white extra-bold label, 8px radius, 32px.
- **Outline (`button-outline`):** white with a 1px green border and green label.

### Product Card

Square photo (`discount-ribbon` in a corner), `product-title`, `product-price` (or `price-pill` on desktop), optional `savings-tag`, then a rating line and the city in `product-meta`.

### Feed Tabs

Text tabs; the active one is green and extra-bold.

## Do's and Don'ts

- Do keep product cards flat: no border, no shadow.
- Do use green for account and navigation, red for prices, orange for savings hints.
- Do use Indonesian number formatting for prices and counts.
- Don't make orange savings text the only place a discount is stated.
- Don't use Tokopedia's logo, mascot or product photos.

## Responsive Behavior

### Breakpoints

Measured: 375px (two-column masonry, bottom nav) and 1280px (six columns, two header rows). In-between breakpoints are recommendations: three columns from 600px, four from 900px.

### Touch Targets

Buttons are 32px tall and feed tabs about 35px; give them 44px of hit area.

### Collapsing Strategy

The desktop header collapses into the search box and greeting row, the category row scrolls sideways, and the grid becomes a masonry of two columns.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #00AA5B
- Main text: `{colors.ink}` #080808
- Secondary text: `{colors.sub}` #6D7588
- Page or main surface: `{colors.canvas}` #FFFFFF
- Other roles: `{colors.title}` #212121, `{colors.body}` #4D4D4D, `{colors.meta}` #525867, `{colors.price}` #D70C4B, `{colors.discount}` #F94D63
- Font: Open Sauce One; see Typography for the full stack and any free substitute.
- Corners: xs 4px, sm 6px, md 8px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional Indonesian marketplace: a search box with a dark outline and "Cari", a greeting row with a green "Masuk" button, a row of shortcut icons, feed tabs with the active one in green, a two-column grid of four flat product cards (photo with discount ribbon, two-line title, red price in Rp, orange savings tag, rating, sales count and city), and a bottom nav. Use gradients for photos. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional Indonesian marketplace: a search box with a dark outline and "Cari", a greeting row with a green "Masuk" button, a row of shortcut icons, feed tabs with the active one in green, a two-column grid of four flat product cards (photo with discount ribbon, two-line title, red price in Rp, orange savings tag, rating, sales count and city), and a bottom nav. Use gradients for photos. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > Line Breaking & Punctuation" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Tokopedia's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-19 from computed styles on the logged-out tokopedia.com home page at 375px and 1280px viewports, light color scheme.
- Product detail, cart and checkout pages were not measured.

## Known Gaps

- Product detail and checkout were not measured.
- Phone and desktop prices use different reds (#D70C4B and #F94D63); this file prefers the darker one for text.
- Dark mode was not measured.
