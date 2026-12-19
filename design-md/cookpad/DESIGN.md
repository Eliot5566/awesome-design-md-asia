---
version: alpha
name: Cookpad-design-analysis
description: Japan's largest recipe-sharing site. Warm and homely, with a beige page tone (#F8F6F2), white cards with 8px corners and a very soft shadow, black bold titles and gray ingredient lines. One orange (#FF9933) marks the "write a recipe" button and premium accents, a pale cream (#FFF3D8) holds premium labels, and dark gray pill chips show the selected filter. Recipe lists put the title and ingredients on the left and a tall photo on the right.

colors:
  primary: "#FF9933"
  on-primary: "#FCFCFB"
  cream: "#FFF3D8"
  gold: "#E9B83F"
  ink: "#000000"
  chip-active: "#4A4A4A"
  on-chip-active: "#FFFFFF"
  sub: "#767676"
  icon: "#939290"
  gray5: "#CECECD"
  hairline: "#ECEBE9"
  page: "#F8F6F2"
  canvas: "#FFFFFF"

typography:
  title-large:
    fontFamily: "'Noto Sans JP', system-ui, -apple-system, 'Segoe UI', Roboto, 'Hiragino Sans', sans-serif"
    fontSize: 28px
    fontWeight: 700
    lineHeight: 1.29
  title-medium:
    fontFamily: "'Noto Sans JP', system-ui, -apple-system, 'Segoe UI', Roboto, 'Hiragino Sans', sans-serif"
    fontSize: 22px
    fontWeight: 700
    lineHeight: 1.36
    letterSpacing: -0.01em
  recipe-title:
    fontFamily: "'Noto Sans JP', system-ui, -apple-system, 'Segoe UI', Roboto, 'Hiragino Sans', sans-serif"
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.33
  nav:
    fontFamily: "'Noto Sans JP', system-ui, -apple-system, 'Segoe UI', Roboto, 'Hiragino Sans', sans-serif"
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.56
  button:
    fontFamily: "'Noto Sans JP', system-ui, -apple-system, 'Segoe UI', Roboto, 'Hiragino Sans', sans-serif"
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.5
  body:
    fontFamily: "'Noto Sans JP', system-ui, -apple-system, 'Segoe UI', Roboto, 'Hiragino Sans', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.43
    letterSpacing: -0.014em
  chip:
    fontFamily: "'Noto Sans JP', system-ui, -apple-system, 'Segoe UI', Roboto, 'Hiragino Sans', sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.38
  ingredients:
    fontFamily: "'Noto Sans JP', system-ui, -apple-system, 'Segoe UI', Roboto, 'Hiragino Sans', sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.25
  tile-label:
    fontFamily: "'Noto Sans JP', system-ui, -apple-system, 'Segoe UI', Roboto, 'Hiragino Sans', sans-serif"
    fontSize: 12px
    fontWeight: 700
    lineHeight: 1.5

rounded:
  xs: 4px
  sm: 6px
  md: 8px
  lg: 16px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  section: 40px
  page-margin: 16px

components:
  button-write:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    height: 48px
  button-outline:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    height: 40px
  search-field:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.chip-active}"
    typography: "{typography.body}"
    rounded: "{rounded.full}"
    height: 40px
  text-field:
    backgroundColor: "{colors.page}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    height: 48px
  page:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
  page-title:
    textColor: "{colors.ink}"
    typography: "{typography.title-large}"
  section-title:
    textColor: "{colors.ink}"
    typography: "{typography.title-medium}"
  recipe-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
  recipe-title:
    textColor: "{colors.ink}"
    typography: "{typography.recipe-title}"
  ingredients:
    textColor: "{colors.sub}"
    typography: "{typography.ingredients}"
  ingredient-separator:
    textColor: "{colors.gray5}"
  premium-label:
    backgroundColor: "{colors.cream}"
    textColor: "{colors.primary}"
    typography: "{typography.chip}"
    rounded: "{rounded.md}"
  premium-icon:
    textColor: "{colors.gold}"
  chip:
    backgroundColor: "{colors.page}"
    textColor: "{colors.chip-active}"
    typography: "{typography.chip}"
    rounded: "{rounded.lg}"
    height: 29px
  chip-active:
    backgroundColor: "{colors.chip-active}"
    textColor: "{colors.on-chip-active}"
    typography: "{typography.chip}"
    rounded: "{rounded.lg}"
    height: 29px
  keyword-tile:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.tile-label}"
    rounded: "{rounded.md}"
  sidebar-link:
    textColor: "{colors.sub}"
    typography: "{typography.nav}"
  icon:
    textColor: "{colors.icon}"
  filter-panel:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
  premium-bar:
    backgroundColor: "{colors.cream}"
    textColor: "{colors.ink}"
  body-text:
    textColor: "{colors.ink}"
    typography: "{typography.body}"
  divider:
    backgroundColor: "{colors.hairline}"
  rank-badge:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.xs}"
  tooltip:
    backgroundColor: "{colors.chip-active}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.sm}"
---

# Cookpad-inspired design analysis

> Unofficial design analysis written from Cookpad's public website (cookpad.com/jp). Not affiliated with, endorsed by, or provided by Cookpad Inc. No logos, mascots, recipe photos or brand artwork are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

Cookpad is where Japanese home cooks share everyday recipes. The site feels like a kitchen notebook rather than a magazine:

- **Warm neutrals.** The page tone is a beige (#F8F6F2) used for text fields and inactive chips; cards are white with 8px corners and a barely visible shadow.
- **Black bold titles, gray details.** Recipe titles are 18px bold black; the ingredient line under them is 12px gray, with light gray `•` between ingredients.
- **One orange for "write".** The `レシピを書く` (write a recipe) button is orange (#FF9933). The same orange marks premium recipe labels, which sit on a pale cream strip (#FFF3D8).
- **Dark gray for "selected".** Filter chips are beige pills; the selected one turns dark gray (#4A4A4A) with white text.
- **Photo on the right.** In recipe lists the photo is a tall image on the right of the card, and the text block takes the left.

Use this file for recipe, cooking, food community and how-to content screens.

## Colors

### Brand & Accent

- **Cookpad orange (`{colors.primary}`, #FF9933):** the write button and premium text. Off-white text on it is only 2.1:1, well below WCAG AA. The site uses it on one 16px button; for anything else on orange, use dark text. Orange text on the cream label strip is 1.9:1, so treat it as decoration and repeat the meaning in dark text where it matters.
- **Cream (`{colors.cream}`, #FFF3D8):** premium labels under recipe photos and the sticky premium bar.
- **Gold (`{colors.gold}`, #E9B83F):** the premium icon next to headings.

### Surface

- **Canvas (`{colors.canvas}`):** page and cards.
- **Page beige (`{colors.page}`, #F8F6F2):** text fields and inactive chips.

### Text

- **Ink (`{colors.ink}`, #000000):** titles and body.
- **Sub (`{colors.sub}`, #767676):** ingredients, counts, sidebar links.
- **Icon (`{colors.icon}`, #939290):** icons.
- **Gray 5 (`{colors.gray5}`, #CECECD):** separators between ingredients and placeholder text.

### Borders

`{colors.hairline}` (#ECEBE9) around the search field and on dividers; #CECECD on outlined buttons.

## Typography

### Font Family

Cookpad serves its own build of Noto Sans (as `noto-sans`) followed by `system-ui`. Use **Noto Sans JP** (SIL OFL) directly.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.title-large}` | 28px | 700 | 1.29 | Desktop page title (22px on phones) |
| `{typography.title-medium}` | 22px | 700 | 1.36 | Section headings |
| `{typography.recipe-title}` | 18px | 700 | 1.33 | Recipe titles in lists |
| `{typography.nav}` | 18px | 400 | 1.56 | Desktop sidebar links |
| `{typography.button}` | 16px | 500 | 1.5 | Buttons |
| `{typography.body}` | 14px | 400 | 1.43 | Body; -0.2px tracking |
| `{typography.chip}` | 14px | 500 | 1.38 | Filter chips, premium labels |
| `{typography.ingredients}` | 12px | 400 | 1.25 | Ingredient lines, two lines max |
| `{typography.tile-label}` | 12px | 700 | 1.5 | Labels under keyword photo tiles |

### Principles

- Titles are bold and black; everything that is a detail is gray and small.
- Recipe titles keep the author's own wording and emoji (`血合い🐟唐揚げ`, `ソース★二段漬けの唐揚げ`); don't strip them.
- Body tracking is slightly negative (-0.2px on 14px).

### CJK Font Stacks

Japanese (primary market): Noto Sans JP, Hiragino Sans. Follow [typography/ja.md](../../typography/ja.md).

### Line Breaking & Punctuation

- Ingredients are listed without commas and separated by a light gray `•`.
- Long recipe titles wrap to two lines; ingredient lines clamp to two lines.

## Layout

### Spacing System

4px base. Recommended: 16px inside cards, 8 to 12px between list cards, 16px page margins on phones.

### Grid & Container

- **Mobile:** a white header with a soft shadow, the page title at 22px bold, then a list of recipe cards (343 x 161px): title, ingredients and the author's 20px avatar on the left, a 120 x 160px photo on the right, a rank badge on ranked lists.
- **Tablet and desktop:** see Desktop Layout.

### Desktop Layout

Measured at 1280px on a recipe collection page:

- **Three columns:** a 250px left sidebar of navigation links (さがす, プレミアムサービス, ...) at 18px in gray with icons; the main column (636px) starting at about 290px; and a 268px right column with a white filter panel (8px radius) and a cream premium panel.
- **Header row:** a 360 x 40px white pill search field with a 1px #ECEBE9 border at the top of the main column, and on the right an outlined ログイン button and the orange `レシピを書く` button (146 x 48px, 8px radius).
- **Keyword tiles:** five per row, each a 119 x 88px photo with a bold 12px label underneath, on a white card with the soft shadow.
- **Filter chips:** `すべて` selected in dark gray, then `1+`, `10+`, `100+` as beige pills (29px tall, 16px radius).
- **Sticky premium bar:** a cream bar along the bottom of the window with a short pitch and a gold button.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Moderate. Cards are compact; the beige and cream surfaces separate areas instead of wide gaps.

## Elevation & Depth

Cards use one very soft shadow, `0 1px 5px rgba(0, 0, 0, 0.1)`. The mobile header adds `0 4px 4px rgba(0, 0, 0, 0.04)`.

## Shapes

- 8px (`{rounded.md}`) on cards, buttons, text fields and panels.
- 16px (`{rounded.lg}`) on filter chips.
- Pills (`{rounded.full}`) on the search field and avatars.
- Premium labels under a photo round only their bottom corners (`0 0 8px 8px`).

## Motion & Micro-interaction

Not measured. Recommended: none beyond hover states on cards; honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Tone:** friendly, encouraging Japanese: `基本からアレンジまで！思わずつくりたくなる「から揚げ」のレシピ集`.
- **Counts as social proof:** `つくれぽ数` (cooked-it reports) as a filter: `1+`, `10+`, `100+`, `1,000+`.
- **Premium framing:** `人気順検索や殿堂入りレシピなど・失敗知らずの人気レシピが見放題！`
- Recipe names are user-written and casual; keep them that way in sample content.

## Components

### Buttons

- **Write (`button-write`):** orange, 48px tall, 8px radius, 16px/500 label.
- **Outline (`button-outline`):** white with a 1px gray border, 8px radius.

### Recipe Card

`recipe-card`: white, 8px radius, soft shadow. Left: optional rank badge, title (`recipe-title`), ingredients (`ingredients`) separated by gray dots, author avatar and name. Right: a tall photo. Premium recipes add a cream label strip under the photo.

### Filter Chips

`chip` (beige, dark gray text) and `chip-active` (dark gray, white text), 29px tall, 16px radius.

### Keyword Tile

`keyword-tile`: a 119 x 88px photo with a 12px bold label under it, in a five-column grid on desktop.

## Do's and Don'ts

- Do keep the page warm: beige and cream, never cool gray.
- Do use orange only for "write a recipe" and premium accents.
- Do put the photo on the right of recipe list cards.
- Don't add heavy shadows or large corner radii.
- Don't use Cookpad's logo, mascot or recipe photos.

## Responsive Behavior

### Breakpoints

Measured: the three-column desktop layout at 1280px and the single-column list at 375px. In-between breakpoints are recommendations: drop the right column under 1024px and the left sidebar under 768px.

### Touch Targets

The write button is 48px tall. Filter chips are 29px tall; give them at least 44px of hit area on touch screens.

### Collapsing Strategy

The left sidebar becomes a menu, the right filter panel moves into a sheet, and the keyword tiles scroll sideways.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #FF9933
- Main text: `{colors.ink}` #000000
- Secondary text: `{colors.sub}` #767676
- Page or main surface: `{colors.page}` #F8F6F2
- Other roles: `{colors.cream}` #FFF3D8, `{colors.gold}` #E9B83F, `{colors.chip-active}` #4A4A4A, `{colors.icon}` #939290, `{colors.gray5}` #CECECD
- Font: Noto Sans JP; see Typography for the full stack and any free substitute.
- Corners: xs 4px, sm 6px, md 8px, lg 16px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional recipe-sharing app in Japanese: a header with a "レシピを書く" button and a search field, a page title, filter chips for つくれぽ数, and three ranked recipe cards with title, ingredients separated by dots, author and a photo on the right. Use emoji for photos. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional recipe-sharing app in Japanese: a header with a "レシピを書く" button and a search field, a page title, filter chips for つくれぽ数, and three ranked recipe cards with title, ingredients separated by dots, author and a photo on the right. Use emoji for photos. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Cookpad's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-19 from computed styles on a cookpad.com/jp recipe collection page (から揚げ) at 375px and 1280px viewports, logged out.
- Recipe detail pages and the Cookpad app were not measured.

## Known Gaps

- No measurements from recipe detail pages (ingredients list, steps) or the posting flow.
- Mobile spacing and in-between breakpoints are recommendations.
- Dark mode was not measured.
