---
version: alpha
name: Wongnai-design-analysis
description: Thailand's restaurant review and food guide. A light blue-gray page (#EDF0F2) with white 8px panels and softly shadowed restaurant cards, a sky blue (#0093E8) for search, tabs and links, and a strong red rating badge (#CD1201) on every listing. Colorful rounded-square category icons sit under a full-width campaign banner, and the Thai interface uses a condensed Thai typeface at modest sizes.

colors:
  primary: "#0093E8"
  primary-text: "#0072B5"
  underline: "#2DA8ED"
  on-primary: "#FFFFFF"
  rating: "#CD1201"
  dot: "#FF1D00"
  ink: "#3D4245"
  strong: "#282D2E"
  sub: "#656C6F"
  muted: "#787F83"
  page: "#EDF0F2"
  field: "#E9ECEE"
  border: "#DEE2E4"
  canvas: "#FFFFFF"

typography:
  section-title:
    fontFamily: "'DB Heavent Now', 'Noto Sans Thai', 'IBM Plex Sans Thai', 'Helvetica Neue', Helvetica, Thonburi, Arial, sans-serif"
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.56
  login:
    fontFamily: "'DB Heavent Now', 'Noto Sans Thai', 'IBM Plex Sans Thai', 'Helvetica Neue', Helvetica, Thonburi, Arial, sans-serif"
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.43
  search:
    fontFamily: "'DB Heavent Now', 'Noto Sans Thai', 'IBM Plex Sans Thai', 'Helvetica Neue', Helvetica, Thonburi, Arial, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
  card-title:
    fontFamily: "'DB Heavent Now', 'Noto Sans Thai', 'IBM Plex Sans Thai', 'Helvetica Neue', Helvetica, Thonburi, Arial, sans-serif"
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.43
  tab:
    fontFamily: "'DB Heavent Now', 'Noto Sans Thai', 'IBM Plex Sans Thai', 'Helvetica Neue', Helvetica, Thonburi, Arial, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.43
  body:
    fontFamily: "'DB Heavent Now', 'Noto Sans Thai', 'IBM Plex Sans Thai', 'Helvetica Neue', Helvetica, Thonburi, Arial, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.43
  rating:
    fontFamily: "'DB Heavent Now', 'Noto Sans Thai', 'IBM Plex Sans Thai', 'Helvetica Neue', Helvetica, Thonburi, Arial, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1
  label:
    fontFamily: "'DB Heavent Now', 'Noto Sans Thai', 'IBM Plex Sans Thai', 'Helvetica Neue', Helvetica, Thonburi, Arial, sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.5
  meta:
    fontFamily: "'DB Heavent Now', 'Noto Sans Thai', 'IBM Plex Sans Thai', 'Helvetica Neue', Helvetica, Thonburi, Arial, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.5
  small:
    fontFamily: "'DB Heavent Now', 'Noto Sans Thai', 'IBM Plex Sans Thai', 'Helvetica Neue', Helvetica, Thonburi, Arial, sans-serif"
    fontSize: 10px
    fontWeight: 400
    lineHeight: 1.4

rounded:
  xs: 4px
  sm: 6px
  md: 8px
  icon: 16px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  section: 24px
  page-margin: 16px

components:
  page:
    backgroundColor: "{colors.page}"
    textColor: "{colors.ink}"
  panel:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
  search-field:
    backgroundColor: "{colors.field}"
    textColor: "{colors.ink}"
    typography: "{typography.search}"
    rounded: "{rounded.md}"
    height: 36px
  search-button:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
    height: 36px
  location-field:
    backgroundColor: "{colors.field}"
    textColor: "{colors.ink}"
    typography: "{typography.search}"
    rounded: "{rounded.md}"
    height: 36px
  login-link:
    textColor: "{colors.strong}"
    typography: "{typography.login}"
  avatar-button:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.strong}"
    rounded: "{rounded.full}"
  category-icon:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.icon}"
  section-title:
    textColor: "{colors.ink}"
    typography: "{typography.section-title}"
  tab:
    textColor: "{colors.sub}"
    typography: "{typography.tab}"
  tab-active:
    textColor: "{colors.primary-text}"
    typography: "{typography.tab}"
  restaurant-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
  restaurant-name:
    textColor: "{colors.ink}"
    typography: "{typography.card-title}"
  restaurant-category:
    textColor: "{colors.sub}"
    typography: "{typography.small}"
  review-count:
    textColor: "{colors.sub}"
    typography: "{typography.meta}"
  rating-badge:
    backgroundColor: "{colors.rating}"
    textColor: "{colors.on-primary}"
    typography: "{typography.rating}"
    rounded: "{rounded.sm}"
  see-all-link:
    textColor: "{colors.primary-text}"
    typography: "{typography.body}"
  notification-dot:
    backgroundColor: "{colors.dot}"
    rounded: "{rounded.full}"
  tab-underline:
    backgroundColor: "{colors.underline}"
  muted-text:
    textColor: "{colors.muted}"
    typography: "{typography.meta}"
  divider:
    backgroundColor: "{colors.border}"
---

# Wongnai-inspired design analysis

> Unofficial design analysis written from Wongnai's public website (wongnai.com). Not affiliated with, endorsed by, or provided by LINE MAN Wongnai. No logos, category illustrations, food photos or brand artwork are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

Wongnai is Thailand's best-known restaurant review and food guide, now part of LINE MAN Wongnai. The website is a friendly directory:

- **Blue-gray page, white panels.** The page is #EDF0F2; content sits in white panels with 8px corners.
- **Sky blue for search and navigation.** The search button, the active tab, `ดูทั้งหมด` (see all) links and primary buttons are #0093E8.
- **A red rating badge on every listing.** A small red rounded rectangle (#CD1201) with the score in white.
- **Colorful category icons.** Rounded-square icons in different colors (food, cafes and desserts, travel, delivery) with short labels underneath.
- **Soft cards.** Restaurant cards are white with 8px corners and a `0 2px 6px` shadow at 8% black, photo on top, name in bold, category and review count in gray.

Use this file for restaurant guides, review sites, local discovery and food delivery listings.

## Colors

### Brand

- **Sky blue (`{colors.primary}`, #0093E8):** the search button, primary buttons, active tab, links. White on it is 3.3:1 and the blue on white is the same, so it passes AA only for large text. This file adds **blue text (`{colors.primary-text}`, #0072B5)** for small blue text such as tabs and links (5.2:1); keep #0093E8 for fills and icons.
- **Tab underline (`{colors.underline}`, #2DA8ED):** the 2px line under the active tab.

### Rating

- **Rating red (`{colors.rating}`, #CD1201):** rating badges. White text on it is 5.7:1.
- **Notification dot (`{colors.dot}`, #FF1D00):** the small dot on a category icon with news.

### Neutrals

- **Ink (`{colors.ink}`, #3D4245):** titles and body. **Strong (`{colors.strong}`, #282D2E):** the login link and icons.
- **Sub (`{colors.sub}`, #656C6F):** categories, review counts, inactive tabs. 5.4:1 on white.
- **Muted (`{colors.muted}`, #787F83):** hints. 4.1:1.
- **Page (`{colors.page}`, #EDF0F2)** and **field (`{colors.field}`, #E9ECEE):** the page and the header's search and location fields.
- **Border (`{colors.border}`, #DEE2E4):** the avatar button outline and dividers.

## Typography

### Font Family

Wongnai uses **DB Heavent Now**, a commercial condensed Thai typeface, with Helvetica Neue and Thonburi as fallbacks. It is not free. This file substitutes **Noto Sans Thai** (SIL OFL), with IBM Plex Sans Thai (OFL) as a second choice. Both are wider than DB Heavent, so text runs longer at the same size; allow for it in tight spots such as card titles.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.section-title}` | 18px | 700 | 28px | Desktop section titles (16px on phones) |
| `{typography.login}` | 18px | 700 | 1.43 | `เข้าสู่ระบบ` (log in) link |
| `{typography.search}` | 16px | 400 | 24px | Search and location fields |
| `{typography.card-title}` | 14px | 700 | 20px | Restaurant names |
| `{typography.tab}` | 14px | 500 | 20px | Tabs |
| `{typography.body}` | 14px | 400 | 20px | Body, see-all links |
| `{typography.rating}` | 14px | 500 | 1 | Rating badge |
| `{typography.label}` | 12px | 500 | 18px | Category icon labels |
| `{typography.meta}` | 12px | 400 | 18px | Review counts (`1 รีวิว`) |
| `{typography.small}` | 10px | 400 | 14px | Restaurant category (`ชานมไข่มุก`) |

### Principles

- Restaurant names are bold; everything else on a card is regular gray.
- Thai needs generous line height for stacked vowels and tone marks; keep 1.4 or more for body text.
- Latin names inside Thai text (`OWL CHA`, `Users’ Choice`) are left as written.

### CJK Font Stacks

Not applicable; Wongnai is in Thai. Follow [typography/th.md](../../typography/th.md), which covers line breaking without spaces between words.

### Line Breaking & Punctuation

- Thai has no spaces between words, so use a line-breaking library or `word-break: normal` with proper dictionary breaking in the browser; never break inside a word.
- Restaurant names clamp to one line on cards.

## Layout

### Spacing System

4px base. 16px page margins on phones; 8px between cards.

### Grid & Container

- **Mobile (375px):** a 52px white header (logo, search icon, 34px round avatar with a #DEE2E4 outline); a 375 x 211px campaign banner; a row of category icons (about 56px rounded squares) with 12px labels; a white section with a 16px bold title, tabs with a blue active tab and 2px underline, and restaurant cards two across (168 x 183px).
- **Tablet and desktop:** see Desktop Layout.

### Desktop Layout

Measured at 1280px on the home page:

- **Header (80px, white):** the logo; a 180 x 36px gray location field; a 267 x 36px gray search field joined to a 48 x 36px blue search button (8px outer corners); on the right the bold login link with a person icon and a round menu button.
- **Banner:** a full-width campaign image about 320px tall.
- **Category row:** seven icons with labels (120 x 82px cells) starting at x 141px.
- **Panels:** a 984px white panel (8px radius) on the gray page, starting at x 141px. Inside: an 18px bold section title, tabs, and restaurant cards four across (232 x 245px, 8px apart). Further down, a `#Vibes` row of photo cards (184 x 242px) with white titles over the photos.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Comfortable. The gray page frames each white panel, and cards inside panels have small gaps.

## Elevation & Depth

- Cards: `0 2px 6px rgba(0, 0, 0, 0.08)`.
- Dialogs: a deep shadow such as `0 10px 30px rgba(2, 2, 3, 0.28)`.

## Shapes

- 8px (`{rounded.md}`) on panels, cards and fields.
- 6px (`{rounded.sm}`) on rating badges.
- About 16px on category icon squares.
- Round avatar button and notification dot.

## Motion & Micro-interaction

Not measured beyond the icon carousel on phones. Recommended: short fades; honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Friendly Thai labels:** `แนะนำสำหรับคุณ` (recommended for you), `ร้านยอดนิยม` (popular places), `ดูทั้งหมด` (see all).
- **Hashtag sections:** `#Vibes`.
- **Short category names under icons:** `ร้านอาหาร`, `กาแฟ / ของหวาน`, `ที่เที่ยว`.

## Components

### Search

`location-field` and `search-field` in gray, with `search-button` in blue at the end.

### Restaurant Card

`restaurant-card` (white, 8px, soft shadow): photo on top, a `rating-badge`, `restaurant-name`, `restaurant-category`, `review-count`.

### Tabs

Text tabs; the active one is blue with a 2px `tab-underline`.

### Category Icons

Rounded colored squares (about 56px on phones) with `category-icon` labels, scrolling sideways on phones and spread across a row on desktop.

## Do's and Don'ts

- Do keep content in white 8px panels on the blue-gray page.
- Do put a red rating badge on every listing.
- Do use the darker blue (#0072B5) for small blue text.
- Don't use the red for anything but ratings and alerts.
- Don't use Wongnai's logo, illustrations or food photos.

## Responsive Behavior

### Breakpoints

Measured: 375px (two cards across) and 1280px (984px panel, four cards across). In-between breakpoints are recommendations: three cards from 768px.

### Touch Targets

The search button and fields are 36px tall; give them 44px of hit area on touch screens. The avatar button is 34px.

### Collapsing Strategy

The location and search fields collapse into a search icon, the category row scrolls sideways, and card grids drop to two columns.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #0093E8
- Main text: `{colors.ink}` #3D4245
- Secondary text: `{colors.sub}` #656C6F
- Page or main surface: `{colors.page}` #EDF0F2
- Other roles: `{colors.primary-text}` #0072B5, `{colors.underline}` #2DA8ED, `{colors.rating}` #CD1201, `{colors.dot}` #FF1D00, `{colors.strong}` #282D2E
- Font: DB Heavent Now; see Typography for the full stack and any free substitute.
- Corners: xs 4px, sm 6px, md 8px, icon 16px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional Thai food guide: a white header with search and an avatar button, a campaign banner, a row of colored category icons with labels, and a white "แนะนำสำหรับคุณ" section with tabs (active tab in blue with an underline) and a two-column grid of restaurant cards with photo, red rating badge, name, category and review count. Use gradients for photos. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional Thai food guide: a white header with search and an avatar button, a campaign banner, a row of colored category icons with labels, and a white "แนะนำสำหรับคุณ" section with tabs (active tab in blue with an underline) and a two-column grid of restaurant cards with photo, red rating badge, name, category and review count. Use gradients for photos. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > Line Breaking & Punctuation" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Wongnai's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-19 from computed styles on the logged-out wongnai.com home page (Thai) at 375px and 1280px viewports, light color scheme. A cookie consent dialog was open and left unanswered; it did not change the page underneath.
- Restaurant detail pages, reviews and the LINE MAN app were not measured.

## Known Gaps

- Restaurant pages and the review flow were not measured.
- The font substitute is wider than the original.
- Dark mode was not measured.
