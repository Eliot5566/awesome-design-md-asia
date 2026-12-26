---
version: alpha
name: Books-com-tw-design-analysis
description: Taiwan's largest online bookstore. White pages with a leaf green (#12AE57) for navigation, search and the phone tab bar, colored frames around each promotion, book covers shown whole, and red prices (#CD3D35) beside a small outlined discount tag.

colors:
  primary: "#12AE57"
  primary-deep: "#0B7A3C"
  on-primary: "#FFFFFF"
  search-border: "#27B24F"
  deal-frame: "#31B188"
  deal-text: "#1C7D5E"
  price: "#CD3D35"
  orange: "#FF8A00"
  hot: "#FF7205"
  yellow: "#F7BA02"
  lime: "#AFD462"
  ink: "#000000"
  sub: "#626364"
  muted: "#828282"
  muted-text: "#6E6E6E"
  app-bar: "#555555"
  field: "#FAFAFA"
  border: "#D8DAD8"
  canvas: "#FFFFFF"

typography:
  banner-title:
    fontFamily: "'Helvetica Neue', Helvetica, Arial, 'Microsoft JhengHei', 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 50px
    fontWeight: 700
    lineHeight: 1
  deal-title:
    fontFamily: "'Helvetica Neue', Helvetica, Arial, 'Microsoft JhengHei', 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.67
  nav:
    fontFamily: "'Helvetica Neue', Helvetica, Arial, 'Microsoft JhengHei', 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.38
  nav-desktop:
    fontFamily: "'Helvetica Neue', Helvetica, Arial, 'Microsoft JhengHei', 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 15px
    fontWeight: 700
    lineHeight: 2.4
  body:
    fontFamily: "'Helvetica Neue', Helvetica, Arial, 'Microsoft JhengHei', 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.4
  book-title:
    fontFamily: "'Helvetica Neue', Helvetica, Arial, 'Microsoft JhengHei', 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 13px
    fontWeight: 700
    lineHeight: 1.5
  label:
    fontFamily: "'Helvetica Neue', Helvetica, Arial, 'Microsoft JhengHei', 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.5
  tag:
    fontFamily: "'Helvetica Neue', Helvetica, Arial, 'Microsoft JhengHei', 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 13px
    fontWeight: 700
    lineHeight: 1

rounded:
  xs: 3px
  sm: 4px
  md: 8px
  lg: 12px
  tab-bar: 16px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  page-margin: 16px

components:
  page:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
  phone-tab-bar:
    backgroundColor: "{colors.primary-deep}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label}"
    rounded: "{rounded.tab-bar}"
    height: 72px
  measured-green:
    backgroundColor: "{colors.primary}"
  search-field:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    height: 32px
  search-outline:
    backgroundColor: "{colors.search-border}"
  search-field-desktop:
    backgroundColor: "{colors.field}"
    textColor: "{colors.ink}"
    typography: "{typography.nav-desktop}"
    rounded: "{rounded.lg}"
    height: 40px
  search-button-desktop:
    backgroundColor: "{colors.primary-deep}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.lg}"
    height: 38px
  nav-tab:
    textColor: "{colors.sub}"
    typography: "{typography.nav}"
  nav-tab-active:
    textColor: "{colors.primary-deep}"
    typography: "{typography.nav}"
  desktop-nav-bar:
    backgroundColor: "{colors.primary-deep}"
    textColor: "{colors.on-primary}"
    typography: "{typography.nav-desktop}"
    rounded: "{rounded.lg}"
    height: 46px
  category-panel:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
  shortcut-label:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
  deal-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.book-title}"
    rounded: "{rounded.lg}"
  deal-card-strip:
    backgroundColor: "{colors.deal-text}"
    textColor: "{colors.on-primary}"
    typography: "{typography.deal-title}"
    rounded: "{rounded.md}"
    height: 30px
  deal-card-frame:
    backgroundColor: "{colors.deal-frame}"
  promo-frame-orange:
    backgroundColor: "{colors.orange}"
  promo-frame-yellow:
    backgroundColor: "{colors.yellow}"
  book-title:
    textColor: "{colors.ink}"
    typography: "{typography.book-title}"
  price:
    textColor: "{colors.price}"
    typography: "{typography.nav}"
  original-price:
    textColor: "{colors.muted-text}"
    typography: "{typography.label}"
  measured-muted:
    textColor: "{colors.muted}"
    typography: "{typography.label}"
  discount-tag:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.price}"
    typography: "{typography.tag}"
    rounded: "{rounded.xs}"
    height: 18px
  hot-tag:
    backgroundColor: "{colors.hot}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    height: 24px
  keyword-link:
    textColor: "{colors.primary-deep}"
    typography: "{typography.label}"
  cart-count:
    backgroundColor: "{colors.price}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label}"
    rounded: "{rounded.full}"
    height: 16px
  help-button:
    backgroundColor: "{colors.lime}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.full}"
  app-banner:
    backgroundColor: "{colors.app-bar}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body}"
    height: 50px
  cover-outline:
    backgroundColor: "{colors.border}"
---

# 博客來-inspired design analysis

> Unofficial design analysis written from 博客來's public website (books.com.tw). Not affiliated with, endorsed by, or provided by Books.com.tw Co., Ltd.. No logos, book covers, mascots, campaign images or brand artwork are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

博客來 (Books.com.tw) is Taiwan's largest online bookstore, and it sells far more than books. The site feels like a shop during a sale:

- **Leaf green is the frame.** Search outline, active tab, desktop navigation bar and the whole phone tab bar are green (#12AE57, or #27B24F on outlines).
- **Every promotion has its own colored frame.** A 5px orange outline, a yellow one, a teal one, each with a solid title strip on top.
- **Books are shown whole.** Covers keep their own proportions on white and are never cropped.
- **Red price, outlined discount.** `$343` in bold red with a small red-outlined `66折` next to it.
- **Round shortcuts.** 60px circles for the yearly bestseller list, new books and services.

Use this file for bookstores, media shops, membership malls and content-plus-commerce sites.

## Colors

### Brand

- **Leaf green (`{colors.primary}`, #12AE57):** navigation, active states, phone tab bar. White on it is 2.9:1, which only suits icons and large bold text. This file adds **`{colors.primary-deep}` (#0B7A3C)** for bars and buttons with small white text (5.4:1) and for green text on white.
- **Search outline (`{colors.search-border}`, #27B24F)** and **lime (`{colors.lime}`, #AFD462 at 70%)** for the floating help button.

### Promotion

- **Price red (`{colors.price}`, #CD3D35):** prices, discount tags, cart count. 4.8:1 on white.
- **Frames:** teal `{colors.deal-frame}` (#31B188), orange `{colors.orange}` (#FF8A00) and yellow `{colors.yellow}` (#F7BA02), one per promotion. White on the teal is 2.7:1; this file adds a darker strip, `{colors.deal-text}` (#1C7D5E, 5.0:1).
- **Hot tag (`{colors.hot}`, #FF7205):** the `HOT` pill before the search keywords. Use black text (7.6:1).

### Neutrals

- **Black** for titles, **`{colors.sub}` (#626364)** for inactive tabs and secondary links (6.0:1).
- **`{colors.muted}` (#828282)** for the original price is 3.8:1; `{colors.muted-text}` (#6E6E6E) is an added darker gray at 5.0:1.
- **App banner (`{colors.app-bar}`, #555555)** with white text.

### Dark mode

Checked on 2026-12-26 at desktop width with a dark system setting: the page stays light. This file does not invent a dark palette.

## Typography

### Font Family

Helvetica Neue on phones and Helvetica on desktop for Latin and digits, then Microsoft JhengHei for Chinese. No web font is loaded for text; the large campaign lettering is artwork. Use Noto Sans TC (SIL OFL) as the free fallback.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.banner-title}` | 50px | 700 | 1 | Desktop deal banner title (`今日必買`); 25px on phones |
| `{typography.deal-title}` | 18px | 700 | 1.67 | Strip on top of a deal card |
| `{typography.nav}` | 16px | 700 | 1.38 | Phone tabs, desktop section titles, price |
| `{typography.nav-desktop}` | 15px | 700 | 2.4 | Links in the green desktop bar |
| `{typography.body}` | 14px | 400 | 1.4 | General text |
| `{typography.book-title}` | 13px | 700 | 1.5 | Book titles, two lines |
| `{typography.label}` | 13px | 400 | 1.5 | Shortcut labels, original price, keywords |
| `{typography.tag}` | 13px | 700 | 1 | Outlined discount tag |

### Principles

- Bold carries the hierarchy: tabs, deal titles, book titles and prices are all 700.
- Text stays between 13 and 18px. Only a campaign title goes larger.
- The price is one step larger than the title it belongs to.

### CJK Font Stacks

Follow [typography/zh-tw.md](../../typography/zh-tw.md). Set `lang="zh-Hant-TW"`.

### Line Breaking & Punctuation

- Clamp book titles to two lines. Subtitles after a full-width colon may be cut.
- Write discounts as `66折` and `75折`, with a half-width number.
- Prices use a half-width `$` with no space and no decimals.

## Layout

### Spacing System

4px base with 16px margins on phones. Cards sit 16px apart.

### Grid & Container

Measured at 375px on the home page:

- **App banner (50px, gray)**, then a 50px white header with a menu icon, logo, a 205 x 32px search field with a green outline, and a heart.
- **Tabs (42px):** 16px bold, the active one green with an underline as wide as its text.
- **Banners:** a thin campaign strip, then a rounded carousel with dots.
- **Shortcuts:** two rows of 60px circles, 84px apart, with 13px labels.
- **Deals:** a framed block with cards 164px wide: a 30px title strip, the cover, and under it the title, price, tag and a 30px cart button.
- **Tab bar (72px):** green, 16px top corners, five icons with 13px white labels.

### Desktop Layout

Measured at 1280px:

- **Container:** 1180px, from x 43 to 1223.
- **Top bar (40px, white):** service links on the left, account, orders and cart on the right, separated by thin rules.
- **Search:** the logo, then a 480 x 40px field (12px corners) with a scope menu, and a 48px green button at the end; hot keywords in green underneath.
- **Navigation bar (46px, green, 12px top corners):** `全站分類` over the category panel, then store links.
- **Category panel:** 262px wide, white at 90%, 12px bottom corners, floating over the hero with a soft shadow.
- **Hero:** 1180 x 360px. The main column starts at x 343 (880px wide) with rows of four promotion cards.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Little. Frames, strips and color blocks separate the content, and the covers bring most of the color.

## Elevation & Depth

- Category panel: `0 8px 24px rgba(149, 157, 165, 0.2)`.
- Phone tab bar: `0 -8px 8px rgba(0, 0, 0, 0.1)`.
- Help button: `4px 4px 12px rgba(0, 0, 0, 0.15)`.
- Deal cards are flat with a colored frame.

## Shapes

- 8px on fields and strips, 12px on large panels and deal cards, 16px on the top of the tab bar.
- Circles for shortcuts and counters.
- Covers keep square corners, like the printed book.

## Motion & Micro-interaction

Not measured. Recommended: 150ms color changes and no movement in lists; honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Sales language with a deadline:** `今日66折`, `暢銷75折`, `限時`, `最後一天`.
- **Lists people trust:** `年度暢銷書`, `年度口碑榜`.
- **Threshold offers:** `滿$1500現折$120`.

## Components

### Deal Card

`deal-card` with a `deal-card-frame` outline and a `deal-card-strip` title. Inside: the cover on white, `book-title`, `price`, `discount-tag` and a small outlined cart button.

### Search

`search-field` with `search-outline` on phones. `search-field-desktop` holds a scope menu (`全部`) and ends in `search-button-desktop`.

### Shortcuts

60px circles with an icon or cover montage and a `shortcut-label`.

### Navigation

`nav-tab` and `nav-tab-active` on phones; `desktop-nav-bar` with `category-panel` on desktop.

### Discount Tag

`discount-tag`: red text in a 1px red outline with 3px corners, always to the right of the price.

## Do's and Don'ts

- Do show covers whole on a white ground
- Do give each promotion one frame color and keep it to that block
- Do put the discount tag next to the price, not on the cover
- Don't use green for prices
- Don't mix two frame colors in one block
- Don't use 博客來's logo, mascots or real book covers

## Responsive Behavior

### Breakpoints

The site serves separate phone and desktop pages. Measured: 375px and 1280px. For one responsive page, a recommendation: three cards across from 768px and the category panel from 1024px.

### Touch Targets

Tab bar items are 72px tall. The 30px cart button and 32px search field are small; give them 44px of hit area.

### Collapsing Strategy

The green navigation bar becomes scrolling text tabs, the category panel moves behind the menu icon, and account links move into the tab bar.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #12AE57
- Main text: `{colors.ink}` #000000
- Secondary text: `{colors.sub}` #626364
- Page or main surface: `{colors.canvas}` #FFFFFF
- Other roles: `{colors.primary-deep}` #0B7A3C, `{colors.search-border}` #27B24F, `{colors.deal-frame}` #31B188, `{colors.deal-text}` #1C7D5E, `{colors.price}` #CD3D35
- Font: Microsoft JhengHei; see Typography for the full stack and any free substitute.
- Corners: xs 3px, sm 4px, md 8px, lg 12px, tab-bar 16px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional Taiwanese bookstore: an app banner, a header with a green-outlined search field, bold text tabs with the active one in green, a rounded campaign banner, eight round shortcuts, a deal block in a thick orange frame with two book cards (title strip, whole cover, title, red price, outlined discount tag), and a green tab bar with rounded top corners. Draw covers as gradients with invented titles. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional Taiwanese bookstore: an app banner, a header with a green-outlined search field, bold text tabs with the active one in green, a rounded campaign banner, eight round shortcuts, a deal block in a thick orange frame with two book cards (title strip, whole cover, title, red price, outlined discount tag), and a green tab bar with rounded top corners. Draw covers as gradients with invented titles. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Books.com.tw's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-26 from computed styles on the logged-out books.com.tw home page at 375px and 1280px viewports. A campaign pop-up covered the page and was left alone.
- Colors marked as added are not from the site; they are darker versions for small text.

## Known Gaps

- Book pages, reviews, cart and the ebook reader were not measured.
- The active tab underline and carousel dots were read from screenshots, not from styles.
