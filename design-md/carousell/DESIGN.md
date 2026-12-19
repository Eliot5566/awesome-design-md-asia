---
version: alpha
name: Carousell-design-analysis
description: Southeast Asia's classifieds marketplace for buying and selling secondhand. A white page with near-black charcoal text, light gray fills (#F0F1F1) for the search bar and category tiles, square listing photos and plain bold prices. Teal green (#008F79) is the search and link color, and one bright red (#FF2636) is reserved for the Sell button, which floats as a pill on phones. Corners are small (4px) except for chips and the floating button.

colors:
  primary: "#008F79"
  primary-deep: "#026958"
  primary-tint: "#CCE9E4"
  sell: "#FF2636"
  on-color: "#FFFFFF"
  ink: "#2C2C2D"
  body: "#57585A"
  border: "#C5C5C6"
  surface: "#F0F1F1"
  surface-soft: "#F8F8F9"
  canvas: "#FFFFFF"
  dark:
    canvas: "#000000"
    elevated: "#2C2C2D"
    field: "#414244"
    on-surface: "#F0F1F1"
    body: "#C5C5C6"
    muted: "#6D6E71"
    teal: "#00BFA2"
    sell: "#CC1E2B"

typography:
  section:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', 'PingFang TC', 'Noto Sans', sans-serif"
    fontSize: 24px
    fontWeight: 600
    lineHeight: 1.33
  section-mobile:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', 'PingFang TC', 'Noto Sans', sans-serif"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.44
  price:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', 'PingFang TC', 'Noto Sans', sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.5
    fontFeature: "'tnum'"
  button:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', 'PingFang TC', 'Noto Sans', sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.5
  title:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', 'PingFang TC', 'Noto Sans', sans-serif"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.57
  body:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', 'PingFang TC', 'Noto Sans', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.57
  caption:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', 'PingFang TC', 'Noto Sans', sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.67

rounded:
  sm: 4px
  md: 8px
  lg: 20px
  pill: 44px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  section: 40px
  page-margin: 24px

components:
  button-sell:
    backgroundColor: "{colors.sell}"
    textColor: "{colors.on-color}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    height: 32px
  button-sell-floating:
    backgroundColor: "{colors.sell}"
    textColor: "{colors.on-color}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    height: 48px
  button-search:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-color}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    height: 40px
  search-field:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.body}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    height: 48px
  page:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
  section-title:
    textColor: "{colors.ink}"
    typography: "{typography.section}"
  section-title-mobile:
    textColor: "{colors.ink}"
    typography: "{typography.section-mobile}"
  category-tile:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.body}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
  listing-title:
    textColor: "{colors.body}"
    typography: "{typography.title}"
  listing-price:
    textColor: "{colors.ink}"
    typography: "{typography.price}"
  listing-meta:
    textColor: "{colors.body}"
    typography: "{typography.body}"
  chip:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    height: 42px
  chip-active:
    backgroundColor: "{colors.primary-tint}"
    textColor: "{colors.ink}"
    rounded: "{rounded.lg}"
  chip-active-border:
    backgroundColor: "{colors.primary-deep}"
    height: 1px
  link:
    textColor: "{colors.primary}"
    typography: "{typography.body}"
  promo-strip:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
    height: 48px
  header-link:
    textColor: "{colors.ink}"
    typography: "{typography.title}"
  chip-outline:
    backgroundColor: "{colors.border}"
    height: 1px
  avatar:
    rounded: "{rounded.full}"
  surface-band:
    backgroundColor: "{colors.surface-soft}"
  dark-page:
    backgroundColor: "{colors.dark.canvas}"
    textColor: "{colors.dark.body}"
  dark-search:
    backgroundColor: "{colors.dark.field}"
    textColor: "{colors.dark.body}"
    rounded: "{rounded.sm}"
---

# Carousell-inspired design analysis

> Unofficial design analysis written from Carousell's public website (www.carousell.sg, shown in Traditional Chinese with English category names). Not affiliated with, endorsed by, or provided by Carousell. No logos, category illustrations, listing photos or brand artwork are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

Carousell is where people in Singapore, Malaysia, Hong Kong and the Philippines sell their own things. The site is a plain, practical classifieds board:

- **Charcoal and gray.** Text is near-black charcoal (#2C2C2D) for prices and headings and a softer gray (#57585A) for everything else. Search fields and category tiles are light gray (#F0F1F1).
- **Two action colors, two jobs.** Teal green (#008F79) is "find": the search button, keyword links, the selected chip. Red (#FF2636) is "sell": one button, a small square-ish button in the desktop header and a floating pill on phones.
- **Listings are photo, title, price.** Square photos with no corner radius, a two-line 14px semibold title, a 16px semibold price and the condition (`全新`, brand new) underneath.
- **Small corners.** 4px on fields and buttons, 8px on category tiles, 20px only on chips.

Use this file for classifieds, secondhand marketplaces, peer-to-peer selling and listing feeds.

## Colors

### Brand & Accent

- **Teal (`{colors.primary}`, #008F79):** search button, keyword links, selected chip (a 20% teal fill, `{colors.primary-tint}` as the flat equivalent, with a 1px #026958 border). White on it is 4.0:1, just below the 4.5:1 WCAG AA minimum for normal-size text.
- **Sell red (`{colors.sell}`, #FF2636):** only the Sell button. White on it is 3.8:1, also below 4.5:1; the site keeps the label short at 16px semibold.

### Surface

- **Canvas (`{colors.canvas}`):** page and cards.
- **Surface (`{colors.surface}`, #F0F1F1):** search fields, category tiles, the top promo strip.
- **Surface soft (`{colors.surface-soft}`, #F8F8F9):** quiet bands.

### Text

- **Ink (`{colors.ink}`, #2C2C2D):** prices, headings, header links.
- **Body (`{colors.body}`, #57585A):** listing titles, conditions, body copy.

### Borders

`{colors.border}` (#C5C5C6) on chips and outlined controls; #F0F1F1 under the header.

### Dark mode

carousell.sg follows the system dark setting. The page turns pure black (`{colors.dark.canvas}`); headings become `{colors.dark.on-surface}` (#F0F1F1) and body text `{colors.dark.body}` (#C5C5C6). The search field is `{colors.dark.field}` (#414244), selected chips invert to a light fill with `{colors.dark.elevated}` (#2C2C2D) text, the teal brightens to `{colors.dark.teal}` (#00BFA2) so it stays readable on black, and the Sell button deepens to `{colors.dark.sell}` (#CC1E2B). Measured on the Chinese-language view of the Singapore site.

## Typography

### Font Family

System stack (`-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue"`), nothing to replace. Add PingFang TC or Noto Sans TC for Chinese, and Noto Sans for Malay, Indonesian and Filipino pages.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.section}` | 24px | 600 | 1.33 | Desktop section headings ("What would you like to find?") |
| `{typography.section-mobile}` | 18px | 600 | 1.44 | Mobile section headings |
| `{typography.price}` | 16px | 600 | 1.5 | Listing prices |
| `{typography.button}` | 16px | 600 | 1.5 | Sell and search buttons |
| `{typography.title}` | 14px | 600 | 1.57 | Listing titles, header links |
| `{typography.body}` | 14px | 400 | 1.57 | Body, conditions, chips |
| `{typography.caption}` | 12px | 400 | 1.67 | Small meta |

### Principles

- 600 is the only bold weight.
- The price is the darkest, largest text in a listing card.
- Titles are written by sellers, often in English even on Chinese pages; let them wrap to two lines.

### CJK Font Stacks

For the Hong Kong and Taiwan-language pages follow [typography/zh-tw.md](../../typography/zh-tw.md). For Malay and Indonesian follow [typography/id.md](../../typography/id.md).

### Line Breaking & Punctuation

Prices use the local currency prefix with no space: `S$10`. Listing titles clamp to two lines.

## Layout

### Spacing System

8px base. Recommended: 8px between grid cells on phones, 24px on desktop, 24px page margins.

### Grid & Container

- **Mobile:** a 48px header (logo, 註冊, 登入), a 48px gray search field with 4px corners, category tiles, then a two-column listing grid (171px cells, square photos) and a floating red `出售` pill (88 x 48px, 44px radius) at the bottom right.
- **Tablet and desktop:** see Desktop Layout.

### Desktop Layout

Measured at 1280px on the home page:

- **Promo strip:** 48px, #F0F1F1, centered short message.
- **Header:** about 113px, white with a 1px bottom border: logo, category links (收藏, 電子3C, 時尚精品, 居家與服務, 汽車, 賣屋租屋, 所有分類), 註冊 and 登入, and a red `出售` button (64 x 32px, 4px radius). Below it a 709 x 48px gray search field (rounded only on the left), a location field, and a teal 64 x 40px `搜尋` button.
- **Banners:** two 577 x 244px promo banners side by side.
- **Category tiles:** nine per row, 105 x 164px, gray with 8px corners, an illustration over a 14px label.
- **Trending chips:** 42px tall, 20px radius, 1px gray border; the selected chip uses the teal tint and border.
- **Listing rows:** cards about 232px wide.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Utility first. Grids are tight; sections are separated by headings, not by large gaps.

## Elevation & Depth

Flat, except floating elements: the mobile Sell pill and popovers use `0 8px 12px rgba(44, 44, 45, 0.27)` with a 1px `rgba(44, 44, 45, 0.07)` ring.

## Shapes

- 4px (`{rounded.sm}`) on search fields and buttons.
- 8px (`{rounded.md}`) on category tiles.
- 20px (`{rounded.lg}`) on chips.
- 44px (`{rounded.pill}`) on the floating Sell button.
- Circles (`{rounded.full}`) on seller avatars and carousel dots.
- Listing photos have no radius.

## Motion & Micro-interaction

Banner carousels with dots. Recommended: a short scale on the floating Sell button when it appears, and `prefers-reduced-motion` support.

## Voice & Content Strategy

- **Tone:** plain and direct, mixing English and Chinese on Singapore pages: `What would you like to find?`, `為你推薦`.
- **Trust messages:** `Buyer Protection : Lets You Shop With Peace of Mind`.
- **Conditions:** short labels such as `全新` (brand new) under the price.

## Components

### Sell Button

`button-sell` in the desktop header (64 x 32px, 4px radius) and `button-sell-floating` on phones (88 x 48px, fully rounded, with the floating shadow). Always red, always labeled `出售` or `Sell`.

### Search

`search-field` (gray, 48px) plus `button-search` (teal). On desktop a location field sits between them.

### Listing Card

Square photo with no radius, title (`listing-title`, two lines), price (`listing-price`), condition (`listing-meta`). Seller avatar and name above the photo are recommended for feeds.

### Category Tile

`category-tile`: gray, 8px radius, illustration on top, label below.

### Chips

`chip` and `chip-active` for trending searches and filters.

## Do's and Don'ts

- Do keep red for selling and teal for finding.
- Do keep listing photos square and unrounded.
- Do make the price the darkest text in a card.
- Don't use more than one red element on a screen.
- Don't use Carousell's logo, illustrations or listing photos.

## Responsive Behavior

### Breakpoints

Measured at 375px (two columns) and 1280px (wide rows). Recommended in between: three columns at 600px, four at 900px.

### Touch Targets

The floating Sell pill is 48px tall. Chips are 42px tall.

### Collapsing Strategy

The header Sell button becomes the floating pill; category links move into the menu; the location field moves under the search field.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #008F79
- Main text: `{colors.ink}` #2C2C2D
- Page or main surface: `{colors.canvas}` #FFFFFF
- Other roles: `{colors.primary-deep}` #026958, `{colors.primary-tint}` #CCE9E4, `{colors.sell}` #FF2636, `{colors.body}` #57585A, `{colors.border}` #C5C5C6
- Font: PingFang TC; see Typography for the full stack and any free substitute.
- Corners: sm 4px, md 8px, lg 20px, pill 44px, full 9999px
- Dark mode (measured): `{colors.dark.canvas}` #000000, `{colors.dark.elevated}` #2C2C2D, `{colors.dark.field}` #414244, `{colors.dark.on-surface}` #F0F1F1, `{colors.dark.body}` #C5C5C6, `{colors.dark.muted}` #6D6E71, `{colors.dark.teal}` #00BFA2, `{colors.dark.sell}` #CC1E2B

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional secondhand marketplace in Singapore: a header with register and login, a gray search field, four category tiles, trending chips, a two-column grid of four listings with seller, square photo, title, price in S$ and condition, and a floating Sell button. Use emoji for photos. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional secondhand marketplace in Singapore: a header with register and login, a gray search field, four category tiles, trending chips, a two-column grid of four listings with seller, square photo, title, price in S$ and condition, and a floating Sell button. Use emoji for photos. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Carousell's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-19 from computed styles on www.carousell.sg (home page, logged out) at 375px and 1280px viewports.
- Listing detail, chat and the Carousell app were not measured.
- Dark mode measured on 2026-12-20 from the Singapore home page (Chinese interface) at 375px with the browser set to a dark color scheme.

## Known Gaps

- No measurements from listing detail, chat or checkout.
- Grid gaps and in-between breakpoints are recommendations.
