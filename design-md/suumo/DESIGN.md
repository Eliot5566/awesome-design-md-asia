---
version: alpha
name: SUUMO-design-analysis
description: Japan's best-known housing portal. Fresh greens (#55A61B, #6FBA2C) everywhere, a pale blue phone page (#E9F3F7) with white 12px cards, and a classic desktop page with a clickable map of Japan, green-framed panels and buttons with a pressed bottom edge.

colors:
  primary: "#6FBA2C"
  primary-deep: "#37660E"
  strip: "#55A61B"
  on-primary: "#FFFFFF"
  heading: "#68AF29"
  map-border: "#02802E"
  link: "#004CCA"
  link-phone: "#2C709C"
  ink: "#333333"
  ink-green: "#263C2A"
  sub: "#576971"
  notice-text: "#3F535C"
  muted: "#999999"
  muted-text: "#707070"
  page: "#FAFAFA"
  band: "#E9F3F7"
  panel: "#DDE5D7"
  panel-light: "#E8EFE2"
  notice: "#FCFFAA"
  pill-border: "#D7EBF5"
  hairline: "#E7EAEB"
  button-border: "#999999"
  canvas: "#FFFFFF"

typography:
  panel-title:
    fontFamily: "'Hiragino Kaku Gothic Pro', 'Hiragino Sans', Meiryo, 'Noto Sans JP', Helvetica, sans-serif"
    fontSize: 23px
    fontWeight: 700
    lineHeight: 1.4
  card-title:
    fontFamily: "'Hiragino Kaku Gothic Pro', 'Hiragino Sans', Meiryo, 'Noto Sans JP', Helvetica, sans-serif"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.2
  section:
    fontFamily: "'Hiragino Kaku Gothic Pro', 'Hiragino Sans', Meiryo, 'Noto Sans JP', Helvetica, sans-serif"
    fontSize: 15px
    fontWeight: 700
    lineHeight: 1
  button:
    fontFamily: "'Hiragino Kaku Gothic Pro', 'Hiragino Sans', Meiryo, 'Noto Sans JP', Helvetica, sans-serif"
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.4
  body:
    fontFamily: "'Hiragino Kaku Gothic Pro', 'Hiragino Sans', Meiryo, 'Noto Sans JP', Helvetica, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.4
  card-sub:
    fontFamily: "'Hiragino Kaku Gothic Pro', 'Hiragino Sans', Meiryo, 'Noto Sans JP', Helvetica, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.1
  pill:
    fontFamily: "'Hiragino Kaku Gothic Pro', 'Hiragino Sans', Meiryo, 'Noto Sans JP', Helvetica, sans-serif"
    fontSize: 12px
    fontWeight: 700
    lineHeight: 1
  label:
    fontFamily: "'Hiragino Kaku Gothic Pro', 'Hiragino Sans', Meiryo, 'Noto Sans JP', Helvetica, sans-serif"
    fontSize: 12px
    fontWeight: 700
    lineHeight: 1.4
  micro:
    fontFamily: "'Hiragino Kaku Gothic Pro', 'Hiragino Sans', Meiryo, 'Noto Sans JP', Helvetica, sans-serif"
    fontSize: 10px
    fontWeight: 400
    lineHeight: 1.4

rounded:
  xs: 3px
  sm: 5px
  md: 8px
  lg: 12px
  pill: 16px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 10px
  lg: 16px
  page-margin: 16px

components:
  phone-page:
    backgroundColor: "{colors.band}"
    textColor: "{colors.ink}"
  desktop-page:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
  lower-page:
    backgroundColor: "{colors.page}"
  top-strip:
    backgroundColor: "{colors.primary-deep}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label}"
    height: 19px
  measured-strip:
    backgroundColor: "{colors.strip}"
  section-title:
    textColor: "{colors.ink}"
    typography: "{typography.section}"
  section-bar:
    backgroundColor: "{colors.primary}"
  category-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.card-title}"
    rounded: "{rounded.lg}"
    height: 64px
  category-card-sub:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.sub}"
    typography: "{typography.card-sub}"
  pill-link:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.link-phone}"
    typography: "{typography.pill}"
    rounded: "{rounded.pill}"
    height: 32px
  pill-outline:
    backgroundColor: "{colors.pill-border}"
  notice-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.notice-text}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    height: 34px
  notice-band:
    backgroundColor: "{colors.notice}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    height: 43px
  map-panel:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-green}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
  panel-title:
    textColor: "{colors.primary-deep}"
    typography: "{typography.panel-title}"
  measured-heading:
    textColor: "{colors.heading}"
    typography: "{typography.panel-title}"
  region-button:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-green}"
    typography: "{typography.card-title}"
    rounded: "{rounded.md}"
    height: 72px
  region-outline:
    backgroundColor: "{colors.map-border}"
  region-prefectures:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.muted-text}"
    typography: "{typography.micro}"
  measured-muted:
    textColor: "{colors.muted}"
    typography: "{typography.micro}"
  side-panel:
    backgroundColor: "{colors.panel}"
    textColor: "{colors.ink-green}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
  side-panel-title:
    backgroundColor: "{colors.primary-deep}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    height: 28px
  raised-button:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-green}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    height: 42px
  raised-button-outline:
    backgroundColor: "{colors.button-border}"
  advice-panel:
    backgroundColor: "{colors.panel-light}"
    textColor: "{colors.primary-deep}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
  text-link:
    textColor: "{colors.link}"
    typography: "{typography.body}"
  row-divider:
    backgroundColor: "{colors.hairline}"
    height: 1px
---

# SUUMO-inspired design analysis

> Unofficial design analysis written from SUUMO's public website (suumo.jp). Not affiliated with, endorsed by, or provided by Recruit Co., Ltd.. No logos, mascot artwork, illustrations, property photos or brand artwork are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

SUUMO is Recruit's housing portal, known across Japan for its green mascot. The site covers renting, buying, building and renovating, and it keeps the first choice very simple:

- **Green in several shades.** #55A61B, #6FBA2C and #68AF29 for strips, frames and headings; #02802E around map buttons.
- **Pick a purpose first.** Phones show four groups, `借りる` (rent), `買う` (buy), `建てる` (build) and renovation, each with a few large cards.
- **Pick a place on a map.** On desktop the main panel is a map of Japan with a button for each region.
- **Buttons you can feel.** Desktop buttons have a 4px gray inner edge at the bottom, so they look raised.
- **Friendly, not luxurious.** Bright colors, round shapes and a mascot make a big decision feel approachable.

Use this file for property portals, local services, insurance and other sites where people start by choosing a category and a place.

## Colors

### Brand

- **Green (`{colors.primary}`, #6FBA2C):** panel frames, section bars, desktop titles. White on it is 2.4:1. This file uses **`{colors.primary-deep}` (#37660E)**, a green the site has on one desktop panel title, at 6.8:1 for bars with small white text and for green headings.
- **Strip green (`{colors.strip}`, #55A61B):** the thin line of text at the top of the phone page, 3.0:1 with white.
- **Heading green (`{colors.heading}`, #68AF29)** and **map border (`{colors.map-border}`, #02802E)**.

### Links

- **Desktop links (`{colors.link}`, #004CCA):** underlined, 7.2:1.
- **Phone pill links (`{colors.link-phone}`, #2C709C):** 5.3:1.

### Neutrals

- **Ink (`{colors.ink}`, #333333)** for text and **`{colors.ink-green}` (#263C2A)**, a very dark green, on desktop buttons.
- **Sub (`{colors.sub}`, #576971):** second lines on phone cards, 5.7:1.
- **Muted (`{colors.muted}`, #999999):** prefecture names at 10px, 2.8:1. Too light for that size; **`{colors.muted-text}` (#707070)** is an added darker gray at 4.9:1.
- **Backgrounds:** phone band #E9F3F7 and lower page #FAFAFA; desktop panels #DDE5D7 and #E8EFE2; notice band #FCFFAA.

### Dark mode

Checked on 2026-12-26 at desktop width with a dark system setting: the page stays light. This file does not invent a dark palette.

## Typography

### Font Family

Desktop starts with Meiryo, then Hiragino Kaku Gothic Pro. The phone page asks only for the system sans-serif. Use Noto Sans JP (SIL OFL) elsewhere.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.panel-title}` | 23px | 700 | 1.4 | Desktop panel title (`エリアから探す`) |
| `{typography.card-title}` | 16px | 700 | 1.2 | Phone card titles, map region names |
| `{typography.section}` | 15px | 700 | 1 | Phone section titles |
| `{typography.button}` | 14px | 700 | 1.4 | Desktop buttons |
| `{typography.body}` | 12px | 400 | 1.4 | Desktop text and links |
| `{typography.card-sub}` | 12px | 400 | 1.1 | Second line on a phone card |
| `{typography.pill}` | 12px | 700 | 1 | Pill link on phones |
| `{typography.label}` | 12px | 700 | 1.4 | Small headings, links in panels |
| `{typography.micro}` | 10px | 400 | 1.4 | Prefecture names on the map |

### Principles

- Bold is for anything you can choose; regular is for explanation.
- Phone card titles are 16px bold with a 12px line under them.
- Desktop text is small (12px) because the panels are narrow.

### CJK Font Stacks

Follow [typography/ja.md](../../typography/ja.md). Set `lang="ja"` so kanji use Japanese glyph forms.

### Line Breaking & Punctuation

- Split long housing terms into two lines by meaning: `新築` / `マンション`, `中古` / `一戸建て`.
- Separate housing types with a middle dot: `マンション・アパート・一戸建て`.
- On the map, prefecture names are separated by thin bars.

## Layout

### Spacing System

4px base, 16px phone margins, 8px between cards.

### Grid & Container

Measured at 375px on the home page:

- **Header:** a 19px green strip, then a 160px green hero with the logo, history, favorites and menu icons in white.
- **Sheet:** the page rises over the hero with rounded top corners, on pale blue.
- **Notices:** white 34px rows with a red warning icon and a chevron.
- **Groups:** a 15px title with a short green bar at the left edge, then white cards: full width (343 x 64px) or two across (168 x 64px, 8px apart), each with a 48px round photo at the right.
- **Floating button:** a round area search button at the bottom right.

### Desktop Layout

Measured at 1280px:

- **Container:** 950px, from x 159 to 1107.
- **Header:** a 45px green bar with history, `会員登録` (white) and `ログイン` (dark green), then a pale yellow notice band across the page.
- **Scenery:** an illustrated sky and town runs behind the top of the page.
- **Map panel (475 x 628px):** white with a 5px green frame. Region buttons are about 102 x 72px with an #02802E outline and small tails that point at the map.
- **Purpose column (165px):** a green title bar per group with 155px raised buttons under it.
- **Right column (280px):** banner, then a topics box with a 4px green top edge.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Phones are open and calm. Desktop is packed, and the illustrated background fills the margins.

## Elevation & Depth

- Phone cards: a soft shadow such as `0 1px 5px rgba(0, 0, 0, 0.08)`.
- Desktop buttons: `inset 0 -4px 0 #DDDDDD` (map buttons use #CCCCCC).

## Shapes

- 12px on phone cards, 8px on notices and map buttons, 5px on desktop panels and buttons.
- 16px pill links; round photos and round floating button.

## Motion & Micro-interaction

Not measured. Recommended: 150ms color changes and no movement in lists; honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Verbs as categories:** `借りる`, `買う`, `建てる`, `売る・貸す`.
- **A warm invitation** in the hero, then plain labels everywhere else.
- **Help is offered early:** advisors and guides sit beside the search, not at the end.

## Components

### Category Card

`category-card` with `category-card-sub` and a 48px round photo on the right.

### Region Map

`map-panel` with `region-button` items. Provide the same regions as a plain list for keyboard and screen reader users.

### Raised Button

`raised-button` with a 1px gray outline and an inner bottom edge. On press, reduce the edge from 4px to 1px.

### Section Title

`section-title` with a 4px wide `section-bar` at the left edge of the screen.

### Notice

`notice-row` on phones, `notice-band` on desktop.

## Do's and Don'ts

- Do start with purpose, then place
- Do keep cards to two lines and one image
- Do use green for structure and blue for links
- Don't use the raised button style on phones
- Don't rely on the map alone for choosing an area
- Don't use SUUMO's mascot, logo or illustrations

## Responsive Behavior

### Breakpoints

Separate phone and desktop pages. Measured: 375px and 1280px. For one responsive page, a recommendation: show the map from 1024px and region lists below that.

### Touch Targets

Phone cards are 64px tall and pills 32px. Give pills 44px of hit area.

### Collapsing Strategy

The map becomes an area button, the purpose column becomes the main content, and topics move to the end.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #6FBA2C
- Main text: `{colors.ink}` #333333
- Secondary text: `{colors.sub}` #576971
- Page or main surface: `{colors.page}` #FAFAFA
- Other roles: `{colors.primary-deep}` #37660E, `{colors.strip}` #55A61B, `{colors.heading}` #68AF29, `{colors.map-border}` #02802E, `{colors.link}` #004CCA
- Font: Hiragino Kaku Gothic Pro; see Typography for the full stack and any free substitute.
- Corners: xs 3px, sm 5px, md 8px, lg 12px, pill 16px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional Japanese housing portal: a thin green strip, a green hero with a short invitation, a pale blue sheet with two notice rows, and the groups "借りる", "買う" and "建てる", each with a green section bar and white cards that have a bold title, a second line and a round photo, plus a round area search button. Use gradients for photos. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional Japanese housing portal: a thin green strip, a green hero with a short invitation, a pale blue sheet with two notice rows, and the groups "借りる", "買う" and "建てる", each with a green section bar and white cards that have a bold title, a second line and a round photo, plus a round area search button. Use gradients for photos. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out SUUMO's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-26 from computed styles on the logged-out suumo.jp home page at 375px and 1280px viewports.
- The gray marked as added is not from the site.

## Known Gaps

- Search results and property pages were not measured.
- The hero, scenery and map are images, so their colors are not listed.
