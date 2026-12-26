---
version: alpha
name: OpenRice-design-analysis
description: Hong Kong's restaurant guide. A bold yellow header (#FFCB05), white 16px cards on white, smile and cry face counts instead of stars, a deep green (#009342) for booking with reward points on every time slot, and short Cantonese labels set beside Lato.

colors:
  primary: "#FFCB05"
  on-primary: "#3E3E3E"
  booking: "#009342"
  booking-deep: "#007A37"
  on-booking: "#FFFFFF"
  open: "#00B61E"
  open-text: "#0A7F1C"
  more: "#E54E26"
  more-text: "#C23D18"
  ink: "#3E3E3E"
  muted: "#8E8E8E"
  muted-text: "#6B6B6B"
  field: "#F2F2F2"
  placeholder: "#F3F3F3"
  border: "#E5E5E5"
  canvas: "#FFFFFF"

typography:
  page-title:
    fontFamily: "Lato, Arial, 'PingFang HK', 'Noto Sans HK', 'Noto Sans TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 30px
    fontWeight: 700
    lineHeight: 1.5
  name:
    fontFamily: "Lato, Arial, 'PingFang HK', 'Noto Sans HK', 'Noto Sans TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 22px
    fontWeight: 600
    lineHeight: 1.1
  section:
    fontFamily: "Lato, Arial, 'PingFang HK', 'Noto Sans HK', 'Noto Sans TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 20px
    fontWeight: 700
    lineHeight: 1.5
  tab:
    fontFamily: "Lato, Arial, 'PingFang HK', 'Noto Sans HK', 'Noto Sans TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.5
  filter-head:
    fontFamily: "Lato, Arial, 'PingFang HK', 'Noto Sans HK', 'Noto Sans TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.25
  search:
    fontFamily: "Lato, Arial, 'PingFang HK', 'Noto Sans HK', 'Noto Sans TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
  body:
    fontFamily: "Lato, Arial, 'PingFang HK', 'Noto Sans HK', 'Noto Sans TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
  status:
    fontFamily: "Lato, Arial, 'PingFang HK', 'Noto Sans HK', 'Noto Sans TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.43
  card-name:
    fontFamily: "Lato, Arial, 'PingFang HK', 'Noto Sans HK', 'Noto Sans TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.14
  button:
    fontFamily: "Lato, Arial, 'PingFang HK', 'Noto Sans HK', 'Noto Sans TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.7
  slot:
    fontFamily: "Lato, Arial, 'PingFang HK', 'Noto Sans HK', 'Noto Sans TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 12px
    fontWeight: 700
    lineHeight: 1.25
  crumb:
    fontFamily: "Lato, Arial, 'PingFang HK', 'Noto Sans HK', 'Noto Sans TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.5
  reward:
    fontFamily: "Lato, Arial, 'PingFang HK', 'Noto Sans HK', 'Noto Sans TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 10px
    fontWeight: 700
    lineHeight: 2

rounded:
  sm: 6px
  md: 8px
  lg: 16px
  search: 20px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 10px
  lg: 15px
  xl: 20px
  page-margin: 15px

components:
  page:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
  desktop-header:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.filter-head}"
    height: 80px
  search-desktop:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.search}"
    rounded: "{rounded.search}"
    height: 40px
  search-phone:
    backgroundColor: "{colors.field}"
    textColor: "{colors.ink}"
    typography: "{typography.search}"
    rounded: "{rounded.lg}"
    height: 31px
  content-tab:
    textColor: "{colors.ink}"
    typography: "{typography.tab}"
  tab-underline:
    backgroundColor: "{colors.primary}"
    height: 4px
  filter-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
  booking-field:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.muted-text}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    height: 32px
  measured-muted:
    textColor: "{colors.muted}"
    typography: "{typography.body}"
  result-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
  restaurant-name:
    textColor: "{colors.ink}"
    typography: "{typography.name}"
  open-status:
    textColor: "{colors.open-text}"
    typography: "{typography.status}"
  measured-open:
    backgroundColor: "{colors.open}"
  face-count:
    textColor: "{colors.ink}"
    typography: "{typography.status}"
  photo:
    backgroundColor: "{colors.placeholder}"
    rounded: "{rounded.lg}"
  thumbnail:
    backgroundColor: "{colors.placeholder}"
    rounded: "{rounded.md}"
    height: 59px
  booking-button:
    backgroundColor: "{colors.booking-deep}"
    textColor: "{colors.on-booking}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    height: 32px
  measured-booking:
    backgroundColor: "{colors.booking}"
  time-slot:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.slot}"
    rounded: "{rounded.sm}"
    height: 35px
  slot-reward:
    textColor: "{colors.booking-deep}"
    typography: "{typography.reward}"
  more-link:
    textColor: "{colors.more-text}"
    typography: "{typography.body}"
  measured-more:
    textColor: "{colors.more}"
    typography: "{typography.body}"
  phone-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.card-name}"
    rounded: "{rounded.lg}"
  booking-tag:
    backgroundColor: "{colors.booking-deep}"
    textColor: "{colors.on-booking}"
    typography: "{typography.reward}"
    rounded: "{rounded.full}"
    height: 22px
  divider:
    backgroundColor: "{colors.border}"
    height: 1px
---

# OpenRice-inspired design analysis

> Unofficial design analysis written from OpenRice's public website (openrice.com). Not affiliated with, endorsed by, or provided by OpenRice Limited. No logos, restaurant photos, offer posters, face icons or brand artwork are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

OpenRice (開飯喇) is where Hong Kong decides what to eat. It is quick, practical and yellow:

- **Yellow header.** An 80px band of #FFCB05 on desktop with a white search pill; on phones yellow moves to underlines and small buttons.
- **Faces instead of stars.** Each restaurant shows a count of smiles and a count of cries.
- **Green means booking.** Date fields, time slots and the booking button are #009342.
- **Rewards on the slot.** The points you earn are printed under each time, for example `賞15`.
- **Facts in one line.** Open or closed, district and cuisine, separated by thin bars.

Use this file for restaurant guides, booking services and local listings, above all for Hong Kong.

## Colors

### Brand

- **Yellow (`{colors.primary}`, #FFCB05):** header, tab underline, small filled buttons. Always with dark text: #3E3E3E on it is 7.0:1. Never use yellow text on white.

### Booking and status

- **Booking green (`{colors.booking}`, #009342):** outlines, buttons, reward points. White on it is 3.9:1; this file adds **`{colors.booking-deep}` (#007A37)** at 5.4:1 for small text.
- **Open (`{colors.open}`, #00B61E):** `營業中`, 2.7:1 on white. **`{colors.open-text}` (#0A7F1C)** is an added darker value at 5.1:1.
- **More link (`{colors.more}`, #E54E26):** `更多`, 3.8:1; `{colors.more-text}` (#C23D18) is an added darker value at 5.2:1.

### Neutrals

- **Ink (`{colors.ink}`, #3E3E3E)** for almost all text, 10.6:1.
- **Muted (`{colors.muted}`, #8E8E8E):** placeholders, 3.2:1; use `{colors.muted-text}` (#6B6B6B) when it must be read.
- **Field (`{colors.field}`, #F2F2F2)** for the phone search, **border (`{colors.border}`, #E5E5E5)**.

### Dark mode

Checked on 2026-12-26 at desktop width with a dark system setting: the page stays light. This file does not invent a dark palette.

## Typography

### Font Family

**Lato** (SIL OFL) for Latin and digits; Chinese falls through to the system font. Name PingFang HK, Noto Sans HK (SIL OFL) and Microsoft JhengHei in your own stack so the result is predictable.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.page-title}` | 30px | 700 | 1.5 | Desktop page title |
| `{typography.name}` | 22px | 600 | 1.1 | Restaurant name in a desktop result |
| `{typography.section}` | 20px | 700 | 1.5 | Phone section titles |
| `{typography.tab}` | 18px | 600 | 1.5 | Desktop content tabs |
| `{typography.filter-head}` | 16px | 600 | 1.25 | Filter group titles, header links |
| `{typography.search}` | 16px | 400 | 1.5 | Search field; 15px on phones |
| `{typography.body}` | 14px | 400 | 1.5 | Address, district, cuisine, filters |
| `{typography.status}` | 14px | 700 | 1.43 | Opening status, counts |
| `{typography.card-name}` | 14px | 700 | 1.14 | Restaurant name on a phone card |
| `{typography.button}` | 14px | 600 | 1.7 | Booking button |
| `{typography.slot}` | 12px | 700 | 1.25 | Time slot |
| `{typography.crumb}` | 12px | 400 | 1.5 | Breadcrumb, photo counts |
| `{typography.reward}` | 10px | 700 | 2 | Reward points under a time slot |

### Principles

- One dark gray for all text; weight and size set the order.
- 600 and 700 mark names, status and tabs; addresses stay regular.
- Lato is slightly smaller than Chinese at the same size, so numbers look lighter. Use bold for counts.

### CJK Font Stacks

Follow [typography/zh-tw.md](../../typography/zh-tw.md) for the general rules, and set `lang="zh-Hant-HK"` so Hong Kong glyph forms are used. Put a Hong Kong capable face such as PingFang HK or Noto Sans HK (SIL OFL) in the stack, because Cantonese characters such as 搵 and 睇 are missing from some Taiwan fonts.

### Line Breaking & Punctuation

- Write in Hong Kong usage: `搵餐廳`, `訂座`, `外賣自取`, `埋單優惠`.
- Join status, district and cuisine with thin bars.
- Prices use `HK$` or `$` before the number.

## Layout

### Spacing System

5px base in practice: 10, 15 and 20px. Phone margins are 15px.

### Grid & Container

Measured at 375px on the Hong Kong home page:

- **Header (50px):** menu, region name with a chevron, and a 256 x 31px gray search pill.
- **Service links:** two rows of small icons with 11px labels, swiped sideways.
- **Sections:** a 20px title followed on the same line by district tabs (14px, the active one with a yellow underline).
- **Cards:** place cards about 116 x 155px with 8px corners and a white title over the photo; restaurant posts 180px wide with 16px corners, a tall photo, booking tags, the name and counts.

### Desktop Layout

Measured at 1280px on the restaurant search page:

- **Container:** 1240px, from x 13 to 1253, in three columns: 240px filters, 660px results and 300px offers, 20px apart.
- **Header:** a 35px white utility row, then the 80px yellow band: logo, three service links with icons above labels, a 575 x 40px white search field and three round icon buttons (white at 40%).
- **Title row:** a 30px title with a breadcrumb, and 18px tabs with icons and a yellow underline.
- **Filters:** one white card with a map button, date and party fields outlined in green, then groups with chevrons and checkboxes.
- **Result card (660 x 253px):** a 250 x 150px photo with a count, four 59px thumbnails under it, and on the right the name, address, status line, time slots and face counts. A bookmark with its count is at the top right.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Even. Cards have 20px padding, and time slots sit close together so a week of dinner fits in one glance.

## Elevation & Depth

Cards and the filter panel: `0 0 10px rgba(0, 0, 0, 0.1)`. The round arrow button: `0 3px 12px rgba(0, 0, 0, 0.1)`.

## Shapes

- 16px on cards and large photos, 8px on thumbnails and offers, 6px on booking fields and buttons.
- 20px on the search field; circles for icon buttons and avatars.

## Motion & Micro-interaction

Not measured. Recommended: 150ms color changes and no movement in lists; honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Short spoken Cantonese:** `搵餐廳`, `睇相搵食`.
- **Benefits as numbers:** points, percent and dollars.
- **Honest counts:** the cry count is shown next to the smile count.

## Components

### Result Card

`result-card` with `photo`, `thumbnail` items, `restaurant-name`, address, `open-status`, `time-slot` items and `face-count` pairs.

### Time Slot

`time-slot` in a 62px wide box with a green outline and `slot-reward` under the time.

### Filters

`filter-card` with `booking-field` items in green outlines, then checkbox groups.

### Header

`desktop-header` with `search-desktop`; on phones, `search-phone` on white.

### Booking Tag

`booking-tag`: a small green pill with `訂座` on photo cards.

## Do's and Don'ts

- Do pair yellow with dark gray text
- Do show both positive and negative counts
- Do print rewards on the time slot itself
- Don't use yellow for text or thin lines on white
- Don't replace the counts with an average score
- Don't use OpenRice's logo, face icons or photos

## Responsive Behavior

### Breakpoints

Measured: 375px and 1280px. In-between is a recommendation: hide the offers column below 1200px and turn filters into a sheet below 900px.

### Touch Targets

The phone search is 31px tall and time slots are about 35px. Give both 44px of hit area.

### Collapsing Strategy

The yellow band disappears on phones and only accents stay yellow; filters become a sheet, and result cards stack photo above text.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #FFCB05
- Main text: `{colors.ink}` #3E3E3E
- Secondary text: `{colors.muted}` #8E8E8E
- Page or main surface: `{colors.canvas}` #FFFFFF
- Other roles: `{colors.booking}` #009342, `{colors.booking-deep}` #007A37, `{colors.open}` #00B61E, `{colors.open-text}` #0A7F1C, `{colors.more}` #E54E26
- Font: Lato; see Typography for the full stack and any free substitute.
- Corners: sm 6px, md 8px, lg 16px, search 20px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional Hong Kong restaurant guide in Hong Kong Chinese: a header with the region and a gray search pill, two rows of service icons, a yellow campaign banner, a "去邊度食" section with district tabs and place cards, and two review cards with a tall photo, a green booking tag, the name and counts with a smile face. Use gradients and emoji for photos. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional Hong Kong restaurant guide in Hong Kong Chinese: a header with the region and a gray search pill, two rows of service icons, a yellow campaign banner, a "去邊度食" section with district tabs and place cards, and two review cards with a tall photo, a green booking tag, the name and counts with a smile face. Use gradients and emoji for photos. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out OpenRice's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-26 from computed styles on the logged-out Hong Kong pages of openrice.com: the home page at 375px and the restaurant search page at 1280px. A cookie notice was open and left unanswered.
- Colors marked as added are not from the site.

## Known Gaps

- Restaurant pages, reviews and the booking flow were not measured.
- The search page was not measured on phones.
- Face icons are images, so their colors are not listed.
