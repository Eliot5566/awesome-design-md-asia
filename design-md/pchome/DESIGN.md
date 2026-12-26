---
version: alpha
name: PChome24h-design-analysis
description: Taiwan's long-running online mall known for 24-hour delivery. A bold red header (#EA1717) with a white search bar and white category tabs, a light gray page (#F2F2F2) with white 12px cards, and product tiles with 8px photos, coral discount pills, red Montserrat prices and gray original prices. Dense, promotional and very Taiwanese, with Noto Sans TC for text and Montserrat for numbers.

colors:
  primary: "#EA1717"
  on-primary: "#FFFFFF"
  primary-deep: "#AA0000"
  coral: "#FD7777"
  ink: "#2B2B2B"
  body: "#414141"
  muted: "#969696"
  page: "#F2F2F2"
  canvas: "#FFFFFF"
  border: "#C7C7C7"
  hairline: "#E5E5E5"
  link: "#0090EB"

typography:
  section-title:
    fontFamily: "'Noto Sans TC', 'PingFang TC', 'Microsoft JhengHei', Roboto, Helvetica, Arial, sans-serif"
    fontSize: 22px
    fontWeight: 700
    lineHeight: 1.5
  heading:
    fontFamily: "'Noto Sans TC', 'PingFang TC', 'Microsoft JhengHei', Roboto, Helvetica, Arial, sans-serif"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.5
  tab:
    fontFamily: "'Noto Sans TC', 'PingFang TC', 'Microsoft JhengHei', Roboto, Helvetica, Arial, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
  price:
    fontFamily: "Montserrat, 'Noto Sans TC', Roboto, Arial, sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.31
  body:
    fontFamily: "'Noto Sans TC', 'PingFang TC', 'Microsoft JhengHei', Roboto, Helvetica, Arial, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
  price-original:
    fontFamily: "Montserrat, 'Noto Sans TC', Roboto, Arial, sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.5
  label:
    fontFamily: "'Noto Sans TC', 'PingFang TC', 'Microsoft JhengHei', Roboto, Helvetica, Arial, sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.5
  badge:
    fontFamily: "'Noto Sans TC', 'PingFang TC', 'Microsoft JhengHei', Roboto, Helvetica, Arial, sans-serif"
    fontSize: 12px
    fontWeight: 700
    lineHeight: 1.5

rounded:
  xs: 4px
  sm: 8px
  md: 12px
  pill: 100px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  section: 16px
  page-margin: 12px

components:
  page:
    backgroundColor: "{colors.page}"
    textColor: "{colors.ink}"
  header:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
  utility-bar:
    backgroundColor: "{colors.primary-deep}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body}"
  search-field:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    height: 45px
  category-tab:
    textColor: "{colors.on-primary}"
    typography: "{typography.tab}"
  card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
  section-title:
    textColor: "{colors.ink}"
    typography: "{typography.section-title}"
  product-photo:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.sm}"
  product-name:
    textColor: "{colors.ink}"
    typography: "{typography.body}"
  price:
    textColor: "{colors.primary}"
    typography: "{typography.price}"
  price-original:
    textColor: "{colors.muted}"
    typography: "{typography.price-original}"
  discount-pill:
    backgroundColor: "{colors.coral}"
    textColor: "{colors.on-primary}"
    typography: "{typography.badge}"
    rounded: "{rounded.md}"
  points-note:
    textColor: "{colors.coral}"
    typography: "{typography.label}"
  shortcut:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.full}"
  button-outline:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    height: 24px
  bottom-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.muted}"
    typography: "{typography.label}"
  link:
    textColor: "{colors.link}"
    typography: "{typography.body}"
  secondary-text:
    textColor: "{colors.body}"
    typography: "{typography.label}"
  divider:
    backgroundColor: "{colors.hairline}"
  outline:
    backgroundColor: "{colors.border}"
---

# PChome 24h-inspired design analysis

> Unofficial design analysis written from PChome 24h's public website (24h.pchome.com.tw). Not affiliated with, endorsed by, or provided by PChome Online. No logos, mascots, product photos or brand artwork are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

PChome 24h is one of Taiwan's oldest and largest online malls, built around fast delivery. The site is unmistakably promotional:

- **A red header.** Search, category tabs and shortcuts sit on a strong red band (#EA1717); on desktop a darker red utility bar (#AA0000) runs above it.
- **Gray page, white cards.** The page is #F2F2F2; sections are white cards with 12px corners and a hairline bottom shadow.
- **Red prices in Montserrat.** Prices use a Latin geometric font (`$5,998`), red and semibold, with the original price smaller and gray underneath.
- **Coral for deals.** Discount pills (`3折`, 30% of the price) and points notes (`加碼5%P回饋`) use a softer coral (#FD7777).
- **Round red shortcuts.** Promotion shortcuts are red circles with white icons and short labels.

Use this file for Taiwanese e-commerce, electronics and household shopping, and deal-heavy home pages.

## Colors

### Brand

- **Red (`{colors.primary}`, #EA1717):** the header, category tabs, prices and shortcuts. White on it is 4.5:1, just passing AA for body text.
- **Deep red (`{colors.primary-deep}`, #AA0000):** the desktop utility bar. White on it is 7.8:1.
- **Coral (`{colors.coral}`, #FD7777):** discount pills and points notes. White on coral is 2.6:1 and coral on white is also 2.6:1, both under AA; the site uses 12px bold. Keep coral for short badges next to the red price, and state the discount again where people decide.

### Neutrals

- **Ink (`{colors.ink}`, #2B2B2B):** product names, titles. **Body (`{colors.body}`, #414141)** for secondary text.
- **Muted (`{colors.muted}`, #969696):** original prices and bottom-nav labels. 3.0:1 on white, under AA for small text.
- **Page (`{colors.page}`, #F2F2F2)**, **border (`{colors.border}`, #C7C7C7)** and **hairline (`{colors.hairline}`, #E5E5E5).**
- **Link (`{colors.link}`, #0090EB):** rare text links.

## Typography

### Font Family

**Noto Sans TC** (SIL OFL) for text, **Montserrat** (SIL OFL) for prices and numbers, then Roboto, Helvetica and Arial. Both main fonts are free. The stacks above add PingFang TC and Microsoft JhengHei so Traditional Chinese never falls back to a Simplified font.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.section-title}` | 22px | 700 | 33px | Desktop section titles (16px on phones) |
| `{typography.heading}` | 16px | 700 | 24px | Phone section titles (`熱門推薦`) |
| `{typography.tab}` | 16px | 400 | 24px | Category tabs on the red header |
| `{typography.price}` | 16px | 600 | 21px | Prices, Montserrat (`$5,998`) |
| `{typography.body}` | 14px | 400 | 21px | Product names, two lines |
| `{typography.price-original}` | 12px | 500 | 18px | Original price, Montserrat |
| `{typography.label}` | 12px | 500 | 18px | Points notes, nav labels |
| `{typography.badge}` | 12px | 700 | 18px | Discount pills |

### Principles

- Numbers use Montserrat, Chinese uses Noto Sans TC; never set prices in the CJK font.
- Prices start with `$` and use thousands separators (`$19,999`), as Taiwanese shops do for NT dollars.
- Discounts are written the Taiwanese way: `3折` means 30% of the original price.

### CJK Font Stacks

Traditional Chinese (Taiwan). Follow [typography/zh-tw.md](../../typography/zh-tw.md).

### Line Breaking & Punctuation

Product names clamp to two lines and keep the seller's brackets and spacing (`SanDisk Type-C`).

## Layout

### Spacing System

4px base. 12px page margins on phones, 16px between products, 8px inside dense rows.

### Grid & Container

- **Mobile (375px):** an app banner (52px) with an outlined red `立即體驗` button; a red header with the menu, logo, a 215 x 32px white search field (8px radius) and the cart; red category tabs (`精選`, `3C`, `周邊`, `筆電`, ...); a promo carousel with daily deal cards; icon shortcuts with coral offer labels; round red shortcuts; white section cards with rows of 94px products or a two-column grid of 152px products; a white bottom nav with five gray icons.
- **Tablet and desktop:** see Desktop Layout.

### Desktop Layout

Measured at 1280px on the home page:

- **Header (172px, red):** a 37px dark red utility bar with 14px white links (`最近看過`, `購物車`, `我的訂單`, `註冊`, `登入`); the logo and a 600 x 45px white search field (8px radius) with a small scope label (`全站`); a line of 12px white hot keywords; and a row of category links in white.
- **Hero:** an 816 x 302px carousel centered at x 232px, with a narrow icon rail on the left and a member panel on the right.
- **Promo tiles:** three 261 x 98px tiles under the hero.
- **Sections:** white cards on the gray page with 22px bold titles and product rows of 170 x 296px cards, 16px apart, in a container about 1100px wide.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Dense. Cards fill the width, and every gap is used for a badge, a points note or a countdown.

## Elevation & Depth

- Section cards: a hairline `0 2px 0 rgba(43, 43, 43, 0.1)` under the card.
- Product photos: a 1px #F2F2F2 ring.
- The phone search field: `0 4px` soft shadow at 10% ink.

## Shapes

- 12px (`{rounded.md}`) on cards and discount pills.
- 8px (`{rounded.sm}`) on photos, the search field and outlined buttons.
- Circles for shortcuts and points icons; 100px pills for small labels.

## Motion & Micro-interaction

Not measured beyond carousels and countdowns. Recommended: short fades; honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Deal language:** `一日限定`, `驚爆價`, `滿額抽P幣`, `結帳88折`, `最高折$424`.
- **Points everywhere:** `送5%P幣`, `加碼5%P回饋`.
- **Speed:** delivery promises in the name and in banners.

## Components

### Header

`header` (red) with `search-field` and white `category-tab` links; on desktop `utility-bar` on top.

### Product Card

`product-photo` (8px, ring), then a `discount-pill` and `points-note` on one line, `product-name` (two lines), `price` and `price-original`.

### Shortcuts

Red circles (`shortcut`) with white icons and short labels underneath.

## Do's and Don'ts

- Do keep the header red and the page gray with white cards.
- Do set prices in Montserrat, red, with the original price gray below.
- Do use coral only for small deal badges.
- Don't use PChome's logo, mascots or product photos.

## Responsive Behavior

### Breakpoints

Measured: 375px (red header, sideways product rows, bottom nav) and 1280px (172px header, centered hero, product rows). In-between breakpoints are recommendations: three or four products across from 768px.

### Touch Targets

Category tabs and shortcuts are large enough; the outlined app button is 24px tall, so give it 44px of hit area.

### Collapsing Strategy

The utility bar and keyword line hide on phones, the category row scrolls sideways, and the member panel moves into the account tab.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #EA1717
- Main text: `{colors.ink}` #2B2B2B
- Secondary text: `{colors.muted}` #969696
- Page or main surface: `{colors.page}` #F2F2F2
- Other roles: `{colors.primary-deep}` #AA0000, `{colors.coral}` #FD7777, `{colors.body}` #414141, `{colors.canvas}` #FFFFFF, `{colors.border}` #C7C7C7
- Font: Noto Sans TC; see Typography for the full stack and any free substitute.
- Corners: xs 4px, sm 8px, md 12px, pill 100px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional Taiwanese online mall: an app banner, a red header with a menu icon, wordmark, white search field and cart, white category tabs on the red with the active one underlined, a campaign banner beside a one-day deal card, four round red shortcuts, and a white "熱門推薦" panel with a two-column product grid (square photo, coral discount pill, two-line name, red price, struck original price). Use emoji for products. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional Taiwanese online mall: an app banner, a red header with a menu icon, wordmark, white search field and cart, white category tabs on the red with the active one underlined, a campaign banner beside a one-day deal card, four round red shortcuts, and a white "熱門推薦" panel with a two-column product grid (square photo, coral discount pill, two-line name, red price, struck original price). Use emoji for products. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out PChome 24h's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-20 from computed styles on the logged-out 24h.pchome.com.tw home page at 375px and 1280px viewports, light color scheme.
- A full-screen promotion covered part of the desktop page; it was not interacted with.

## Known Gaps

- Product detail, cart and checkout were not measured.
- No dark theme on the website.
