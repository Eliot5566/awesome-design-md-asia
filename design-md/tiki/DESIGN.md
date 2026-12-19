---
version: alpha
name: Tiki-design-analysis
description: Vietnam's homegrown marketplace. A light lavender-gray page (#F5F5FA) with white 8px panels, Inter type, a bright blue (#0A68FF) for the search button, active nav and app prompts, and a deep navy (#003EA1) for the brand tagline and trust messages. Products show a square photo, a two-line title, a red price (#FF424E) with a superscript dong sign, a small gray discount chip and the delivery promise under a hairline.

colors:
  primary: "#0A68FF"
  on-primary: "#FFFFFF"
  link: "#0B74E5"
  navy: "#003EA1"
  ink: "#27272A"
  strong: "#38383D"
  sub: "#808089"
  price: "#FF424E"
  badge: "#FF424F"
  flash-pink: "#FFDBDE"
  flash-rose: "#FFAAAF"
  mint: "#EFFFF4"
  page: "#F5F5FA"
  border: "#DDDDE3"
  hairline: "#EBEBF0"
  canvas: "#FFFFFF"

typography:
  section-title:
    fontFamily: "Inter, 'Be Vietnam Pro', Arial, sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.5
  price:
    fontFamily: "Inter, 'Be Vietnam Pro', Arial, sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.5
  nav:
    fontFamily: "Inter, 'Be Vietnam Pro', Arial, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.5
  body:
    fontFamily: "Inter, 'Be Vietnam Pro', Arial, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
  label:
    fontFamily: "Inter, 'Be Vietnam Pro', Arial, sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.5
  product-title:
    fontFamily: "Inter, 'Be Vietnam Pro', Arial, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.5
  small:
    fontFamily: "Inter, 'Be Vietnam Pro', Arial, sans-serif"
    fontSize: 10px
    fontWeight: 400
    lineHeight: 1.5

rounded:
  xs: 4px
  sm: 8px
  md: 12px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  section: 16px
  page-margin: 16px

components:
  page:
    backgroundColor: "{colors.page}"
    textColor: "{colors.ink}"
  panel:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.sm}"
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.nav}"
    rounded: "{rounded.xs}"
    height: 32px
  search-field:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    height: 40px
  search-button:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
  nav-active:
    textColor: "{colors.primary}"
    typography: "{typography.nav}"
  nav-link:
    textColor: "{colors.sub}"
    typography: "{typography.body}"
  tagline:
    textColor: "{colors.navy}"
    typography: "{typography.nav}"
  trust-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
  section-title:
    textColor: "{colors.ink}"
    typography: "{typography.section-title}"
  category-tile:
    backgroundColor: "{colors.page}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
  product-title:
    textColor: "{colors.ink}"
    typography: "{typography.product-title}"
  product-price:
    textColor: "{colors.price}"
    typography: "{typography.price}"
  discount-chip:
    backgroundColor: "{colors.page}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
  price-original:
    textColor: "{colors.sub}"
    typography: "{typography.small}"
  delivery-line:
    textColor: "{colors.sub}"
    typography: "{typography.small}"
  cart-badge:
    backgroundColor: "{colors.badge}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.sm}"
  flash-bar:
    backgroundColor: "{colors.flash-pink}"
    textColor: "{colors.ink}"
  flash-fill:
    backgroundColor: "{colors.flash-rose}"
  promo-mint:
    backgroundColor: "{colors.mint}"
    textColor: "{colors.ink}"
  link:
    textColor: "{colors.link}"
    typography: "{typography.label}"
  heading-strong:
    textColor: "{colors.strong}"
    typography: "{typography.section-title}"
  divider:
    backgroundColor: "{colors.hairline}"
  field-outline:
    backgroundColor: "{colors.border}"
---

# Tiki-inspired design analysis

> Unofficial design analysis written from Tiki's public website (tiki.vn). Not affiliated with, endorsed by, or provided by Tiki Corporation. No logos, mascot, product photos or brand artwork are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

Tiki is a Vietnamese online marketplace that started with books and now sells nearly everything, with a fast-delivery promise. Its web store is tidy and blue:

- **Lavender-gray page, white panels.** The page is #F5F5FA; the sidebar, carousels and product rows sit in white panels with 8px corners.
- **Blue for action.** The search button label, the active `Trang chủ` (home) link and the `Mở app` (open app) button are bright blue (#0A68FF).
- **Navy for trust.** The tagline `Tốt & Nhanh` (good and fast) and the `Cam kết` (our promise) bar use a deep navy (#003EA1).
- **Red prices with a superscript ₫.** `1.423.000₫` in red, the dong sign raised and smaller.
- **Quiet details.** A gray discount chip (`-19%`), a tiny struck price, and the delivery promise (`Giao siêu tốc 2h`) under a hairline.

Use this file for marketplaces, bookstores and retail catalogs that want a clean, trustworthy look.

## Colors

### Brand

- **Tiki blue (`{colors.primary}`, #0A68FF):** primary actions and the active nav item. White on it is 4.7:1, which passes AA.
- **Link blue (`{colors.link}`, #0B74E5):** small links and promo strip text. 4.5:1.
- **Navy (`{colors.navy}`, #003EA1):** the tagline and trust headings. 9.5:1.

### Deals

- **Price red (`{colors.price}`, #FF424E):** prices. 3.4:1 on white, under AA for 16px semibold; the site uses it for every price. If you need AA, darken it (for example #D92B37, 4.8:1) and keep the hue.
- **Cart badge (`{colors.badge}`, #FF424F).**
- **Flash pinks (`{colors.flash-pink}` #FFDBDE, `{colors.flash-rose}` #FFAAAF):** flash-sale progress bars.
- **Mint (`{colors.mint}`, #EFFFF4):** occasional promo backgrounds.

### Neutrals

- **Ink (`{colors.ink}`, #27272A):** titles and body. **Strong (`{colors.strong}`, #38383D)** for some headings.
- **Sub (`{colors.sub}`, #808089):** most secondary text, struck prices, nav links. 3.9:1 on white, under AA for small text; keep it to supporting text.
- **Page (`{colors.page}`, #F5F5FA):** the page, discount chips and category tiles.
- **Border (`{colors.border}`, #DDDDE3)** on the search field; **hairline (`{colors.hairline}`, #EBEBF0)** for dividers.

## Typography

### Font Family

**Inter** (SIL OFL) with Arial as the fallback. Inter covers Vietnamese diacritics well. The stack above adds Be Vietnam Pro (also OFL) as a second choice.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.section-title}` | 16px | 600 | 24px | Section titles (`Ngành hàng bán chạy`) |
| `{typography.price}` | 16px | 600 | 24px | Prices; the ₫ is a 12px superscript |
| `{typography.nav}` | 14px | 500 | 21px | Active nav, app button |
| `{typography.body}` | 14px | 400 | 21px | Search, nav links, body |
| `{typography.label}` | 12px | 500 | 18px | Trust bar items, discount chip |
| `{typography.product-title}` | 12px | 400 | 18px | Product titles, two lines |
| `{typography.small}` | 10px | 400 | 15px | Struck price, delivery promise |

### Principles

- Semibold (600) is the heaviest weight; it marks prices, section titles and the tagline.
- Prices use Vietnamese formatting: dots for thousands and a raised ₫ after the number (`1.750.000₫`).
- The interface is compact; most text is 12px.

### CJK Font Stacks

Not applicable; Tiki is in Vietnamese (Latin script with diacritics). Follow [typography/vi.md](../../typography/vi.md), especially the line-height advice for stacked diacritics.

### Line Breaking & Punctuation

- Product titles clamp to two lines.
- Keep Vietnamese words whole; never hyphenate.

## Layout

### Spacing System

4px base. 16px page margins on phones; 16px between panels on desktop; 8 to 16px between products.

### Grid & Container

- **Mobile (375px):** an app banner with a blue `Mở app` button (74 x 31px, 4px radius); a white search box (8px radius, 1px #DDDDE3) inside a white 12px card with a #EBEBF0 border; a 343 x 193px banner carousel; a row of 64 x 81px shortcut icons; product rows three across (106px cards, 12px gaps) in white panels on the gray page.
- **Tablet and desktop:** see Desktop Layout.

### Desktop Layout

Measured at 1280px on the home page:

- **Top strip:** a 12px semibold blue line about free shipping, centered.
- **Header:** the logo with the navy tagline under it; a 593px search input joined to a `Tìm kiếm` button with blue text (8px outer corners); then `Trang chủ` in blue, `Tài khoản` in gray, and the cart with a red count badge. Under the search, quick keywords in 14px gray and the delivery address on the right (`Giao đến:`).
- **Trust bar (45px, white):** navy `Cam kết`, then 12px/500 promises with small icons (`100% hàng thật`, `Freeship mọi đơn`, ...).
- **Two columns:** a 230px white sidebar (8px radius) with a promo block and the category list with icons; the main column (946px from x 294px) with the banner carousel, 100 x 96px shortcut tiles, category tiles (180 x 219px, #F5F5FA fill, 12px radius) and product rows (151px cards with 149px square photos, 8px apart).

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Compact. Panels sit close together on the gray page; inside them, products are separated by small gaps rather than borders.

## Elevation & Depth

Almost flat. A few floating elements (the floating help buttons, dropdowns) use `0 2px 8px` to `0 4px 16px` shadows at 20% black.

## Shapes

- 8px (`{rounded.sm}`) on panels, the search field and discount chips.
- 12px (`{rounded.md}`) on category tiles and the phone search card.
- 4px (`{rounded.xs}`) on the app button.
- Product photos are square-cornered.

## Motion & Micro-interaction

Not measured beyond carousels. Recommended: quick fades; honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Promises up front:** `100% hàng thật` (100% genuine), `Freeship mọi đơn` (free shipping on every order), `Hoàn 200% nếu hàng giả` (200% refund if fake).
- **Speed:** `Giao siêu tốc 2h` (super-fast 2-hour delivery).
- **Short category names in lowercase:** `điện gia dụng`, `xe cộ`, `mẹ & bé`.

## Components

### Search

`search-field` (white, 8px, 1px #DDDDE3 border) joined to `search-button` (white with blue text).

### Product Card

Square photo, `product-title`, `product-price` with a superscript ₫, then `discount-chip` and `price-original` on one line, and `delivery-line` under a `divider`.

### Trust Bar

`trust-bar`: white strip with navy heading and icon-plus-text promises separated by thin vertical lines.

## Do's and Don'ts

- Do keep the page lavender-gray and content in white 8px panels.
- Do use blue for actions and navy for trust messages.
- Do raise and shrink the ₫ sign after prices.
- Don't use the red for anything but prices and counts.
- Don't use Tiki's logo, mascot or product photos.

## Responsive Behavior

### Breakpoints

Measured: 375px (single column, three products across) and 1280px (sidebar plus main column). In-between breakpoints are recommendations: drop the sidebar under 1024px.

### Touch Targets

The search field is 38px and the app button 31px tall; give them 44px of hit area.

### Collapsing Strategy

The sidebar becomes a category menu, the trust bar scrolls sideways or hides, and product rows go from six-plus across to three.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #0A68FF
- Main text: `{colors.ink}` #27272A
- Secondary text: `{colors.sub}` #808089
- Page or main surface: `{colors.page}` #F5F5FA
- Other roles: `{colors.link}` #0B74E5, `{colors.navy}` #003EA1, `{colors.strong}` #38383D, `{colors.price}` #FF424E, `{colors.badge}` #FF424F
- Font: Inter; see Typography for the full stack and any free substitute.
- Corners: xs 4px, sm 8px, md 12px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional Vietnamese marketplace: an app banner with a blue "Mở app" button, the logo with a navy tagline, a search field inside a bordered white card, a blue promo banner, a row of shortcut icons, and a white "Gợi ý hôm nay" panel with three products (square photo, two-line title, red price with a raised ₫, gray discount chip, delivery promise under a hairline). Use gradients for photos. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional Vietnamese marketplace: an app banner with a blue "Mở app" button, the logo with a navy tagline, a search field inside a bordered white card, a blue promo banner, a row of shortcut icons, and a white "Gợi ý hôm nay" panel with three products (square photo, two-line title, red price with a raised ₫, gray discount chip, delivery promise under a hairline). Use gradients for photos. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > Line Breaking & Punctuation" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Tiki's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-19 from computed styles on the logged-out tiki.vn home page at 375px and 1280px viewports, light color scheme.
- Product detail, cart and checkout were not measured.

## Known Gaps

- Product detail and checkout pages were not measured.
- The Tiki app may differ from the website.
- Dark mode was not measured.
