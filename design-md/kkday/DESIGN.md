---
version: alpha
name: KKday-design-analysis
description: Taiwan's travel experiences marketplace. A bright turquoise (#26BEC9) brand color on a white page, used for the phone header band, the search button, rating stars and the selected filter. Big round search pills, soft gray keyword chips, a row of colorful category icons and white tour cards with 12px corners and photo tops. Text is a neutral charcoal (#212121) with gray details, and prices are bold Helvetica numerals ending in 起.

colors:
  primary: "#26BEC9"
  primary-button: "#1AB6C1"
  primary-text: "#138184"
  primary-tint: "#F0FAFB"
  on-primary: "#FFFFFF"
  ink: "#212121"
  sub: "#727272"
  light: "#999999"
  placeholder: "#9C9DA0"
  chip: "#F1F4F8"
  border: "#D5D6DB"
  search-border: "#E6E9ED"
  canvas: "#FFFFFF"

typography:
  hero:
    fontFamily: "'Noto Sans TC', 'PingFang TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 48px
    fontWeight: 600
    lineHeight: 1.2
  section-title:
    fontFamily: "'Noto Sans TC', 'PingFang TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.25
  card-heading:
    fontFamily: "'Noto Sans TC', 'PingFang TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.44
  search:
    fontFamily: "'Noto Sans TC', 'PingFang TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
  price:
    fontFamily: "'Helvetica Neue', Helvetica, Arial, 'Noto Sans TC', sans-serif"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1
  card-title:
    fontFamily: "'Noto Sans TC', 'PingFang TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.43
  body:
    fontFamily: "'Noto Sans TC', 'PingFang TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.43
  small:
    fontFamily: "'Noto Sans TC', 'PingFang TC', 'Microsoft JhengHei', sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.33

rounded:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  sheet: 32px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  gutter: 15px
  lg: 16px
  xl: 24px
  section: 48px
  page-margin: 16px

components:
  page:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
  header-band:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.ink}"
  sheet:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.sheet}"
  search-field:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.placeholder}"
    typography: "{typography.search}"
    rounded: "{rounded.sheet}"
    height: 64px
  search-button:
    backgroundColor: "{colors.primary-button}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.lg}"
    height: 32px
  keyword-chip:
    backgroundColor: "{colors.chip}"
    textColor: "{colors.sub}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    height: 32px
  filter-chip:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    height: 38px
  filter-chip-active:
    backgroundColor: "{colors.primary-tint}"
    textColor: "{colors.primary-text}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    height: 38px
  category-icon:
    textColor: "{colors.ink}"
    typography: "{typography.small}"
  section-title:
    textColor: "{colors.ink}"
    typography: "{typography.section-title}"
  tour-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
  tour-title:
    textColor: "{colors.ink}"
    typography: "{typography.card-title}"
  rating-count:
    textColor: "{colors.sub}"
    typography: "{typography.small}"
  price:
    textColor: "{colors.ink}"
    typography: "{typography.price}"
  photo-tag:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.small}"
    rounded: "{rounded.xs}"
  city-card-title:
    textColor: "{colors.on-primary}"
    typography: "{typography.card-heading}"
  hero-title:
    textColor: "{colors.on-primary}"
    typography: "{typography.hero}"
  header-link:
    textColor: "{colors.sub}"
    typography: "{typography.body}"
  app-link:
    textColor: "{colors.primary-text}"
    typography: "{typography.body}"
  muted-text:
    textColor: "{colors.light}"
    typography: "{typography.small}"
  divider:
    backgroundColor: "{colors.border}"
  search-outline:
    backgroundColor: "{colors.search-border}"
---

# KKday-inspired design analysis

> Unofficial design analysis written from KKday's public website (kkday.com, Traditional Chinese). Not affiliated with, endorsed by, or provided by KKday. No logos, category icons, tour photos or brand artwork are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

KKday is a Taiwanese marketplace for tours, tickets, rail passes and travel extras across Asia. The site is light and cheerful:

- **Turquoise brand color.** On phones the header is a turquoise band (#26BEC9) with a white sheet curving up over it (32px top corners). The same color fills the search button, the rating stars and the selected filter's outline.
- **Round search everywhere.** A white pill search field sits at the top of every page; on desktop it floats over a full-width travel photo.
- **Soft gray chips.** Popular searches (`日本esim`, `北海道`, `沖繩`) are gray pills with gray text.
- **Colorful category icons.** A sideways row of illustrated icons with short labels (`門票/體驗`, `eSIM/WiFi`, `交通`).
- **White tour cards.** 12px corners, the photo on top with a small white tag (`月中快閃限定`), a three-line title, a turquoise star rating and a bold price ending in 起 (from).

Use this file for travel booking, activities and tickets marketplaces, and any consumer catalog that needs a bright, friendly feel.

## Colors

### Brand

- **Turquoise (`{colors.primary}`, #26BEC9):** the phone header band, rating stars, selected filter outline, carousel dots. White text on it is only 2.3:1, so the site never puts body text on it; use it for fills and icons. Dark ink (#212121) on it is 7.1:1 if you need text.
- **Search button (`{colors.primary-button}`, #1AB6C1):** a slightly deeper turquoise behind a white search icon.
- **Turquoise text (`{colors.primary-text}`, #138184):** links such as `下載 App 享優惠`. 4.7:1 on white, the only turquoise that passes AA for text. Use it whenever turquoise text must be read. The selected filter chip on the site uses #26BEC9 text on #F0FAFB, which is 2.1:1; this file sets the selected chip text to #138184 instead.
- **Turquoise tint (`{colors.primary-tint}`, #F0FAFB):** selected filter chip fill.

### Neutrals

- **Ink (`{colors.ink}`, #212121):** titles, prices, body.
- **Sub (`{colors.sub}`, #727272):** header links, keyword chip text, review counts. 4.8:1 on white and 4.4:1 on the chip gray.
- **Light (`{colors.light}`, #999999)** and **placeholder (`{colors.placeholder}`, #9C9DA0):** hints and placeholder text only.
- **Chip gray (`{colors.chip}`, #F1F4F8):** keyword chips.
- **Border (`{colors.border}`, #D5D6DB):** filter chip outlines. **Search border (`{colors.search-border}`, #E6E9ED):** the 2px outline of the desktop search pill.

## Typography

### Font Family

Interface text uses **Noto Sans TC** (SIL OFL), then Microsoft YaHei. Prices use **Helvetica Neue** so the numerals look compact and Latin. The stack above puts PingFang TC and Microsoft JhengHei after Noto Sans TC, which suits Taiwan better than the site's Simplified Chinese fallback.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.hero}` | 48px | 600 | 1.2 | Desktop hero headline over the photo (`我的天 超好玩`) |
| `{typography.section-title}` | 24px | 700 | 30px | Section titles (`探索 KKday 熱門城市`) |
| `{typography.card-heading}` | 18px | 700 | 26px | City names over photos, in white |
| `{typography.search}` | 16px | 400 | 24px | Desktop search placeholder |
| `{typography.price}` | 16px | 700 | 1 | Prices (`NT$ 805`), Helvetica |
| `{typography.card-title}` | 14px | 500 | 20px | Tour titles, three lines max |
| `{typography.body}` | 14px | 400 | 20px | Chips, nav links, body |
| `{typography.small}` | 12px | 400 | 16px | Icon labels, review counts, photo tags |

### Principles

- Titles are medium weight, not bold, inside cards; only the price is bold.
- Prices put the currency first and 起 after the number in a smaller 14px/500: `NT$ 12,400 起`.
- Ratings are a turquoise star, the score at 14px/500 and the review count in gray: `4.8 (476)`.

### CJK Font Stacks

Traditional Chinese (Taiwan) is the edition measured. Follow [typography/zh-tw.md](../../typography/zh-tw.md).

### Line Breaking & Punctuation

- Tour titles mix full-width separators and bars: `Taiwan PASS 台鐵版｜台鐵＋捷運＋景區`. Keep them as written.
- Clamp tour titles to three lines with an ellipsis.

## Layout

### Spacing System

4px base. 16px page margins on phones; a 1140px container on desktop with 15px gutters between cards.

### Grid & Container

- **Mobile (375px):** an app banner, then a turquoise header band with the logo; a white sheet with 32px top corners holds a 343 x 40px white search pill with a turquoise search button; a row of gray keyword chips; the category icon row (62 x 84px cells); filter chips (38px, 8px radius); a two-column masonry of 168px tour cards, 8px apart.
- **Tablet and desktop:** see Desktop Layout.

### Desktop Layout

Measured at 1280px on the home page:

- **Header (60px, white):** the logo on the left; on the right `下載 App 享優惠` in turquoise text, language, currency, cart and `登入/註冊` in gray.
- **Category nav:** a row of 14px links with small icons (`目的地`, `最新優惠`, `門票/體驗`, ...).
- **Hero:** a full-width travel photo about 450px tall with a centered 48px/600 white headline and a 624 x 64px white search pill (32px radius, 2px #E6E9ED outline, soft shadow, 16px placeholder).
- **Sections:** 24px bold titles at the container edge (x 63px, 1140px wide). Category tiles six across (178 x 181px), city photo cards (370 x 165px) with white city names, and tour cards four across (274 x 321px), all 15px apart.
- **Sticky campaign banner** along the bottom of the window during sales.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Airy. Sections are well separated, cards have 15px gutters, and the hero photo gives the page a large calm area at the top.

## Elevation & Depth

- The desktop search pill: `0 1px 4px rgba(38, 50, 56, 0.12)` plus its 2px outline.
- Photo tags: `0 2px 24px rgba(38, 50, 56, 0.12)`.
- Some photo cards: `0 2px 8px rgba(0, 0, 0, 0.08)`.

## Shapes

- 32px on the search pill and the phone header sheet's top corners.
- 16px on keyword chips and the search button.
- 12px on tour cards; the photo's top corners match (`12px 12px 0 0`).
- 8px on filter chips.
- 4px on photo tags.

## Motion & Micro-interaction

Carousels slide sideways with dot indicators. Not otherwise measured. Recommended: short hover lifts on cards; honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Playful Taiwanese Mandarin:** `我的天 超好玩`, `全球旅遊神隊友`.
- **Deals stated as numbers and dates:** `12.17-12.19 快閃日`, `App 首次訂購滿 1500 現折 90`.
- **Prices start from:** always `起` after the price.
- Sample content should be real-sounding tours, passes and tickets in Asian cities.

## Components

### Search

`search-field`: white pill (40px on phones, 64px on desktop) with `search-button` (turquoise, white icon) at the right end.

### Chips

- `keyword-chip`: gray pill, 32px, gray 14px text.
- `filter-chip`: white, 1px #D5D6DB border, 8px radius, 38px. `filter-chip-active`: turquoise outline, tint fill, turquoise text.

### Tour Card

`tour-card`: white, 12px radius. Photo on top (with an optional `photo-tag`), `tour-title`, a star rating with `rating-count`, and `price`.

### Category Icons

Square illustrated icons, about 48px, with a 12px label under each, in a row that scrolls sideways on phones and becomes six tiles across on desktop.

## Do's and Don'ts

- Do use turquoise for fills, icons and stars; use #138184 when turquoise text must be readable.
- Do keep search as a large white pill.
- Do end prices with 起 and keep them in a Latin font.
- Don't put white text on the turquoise.
- Don't use KKday's logo, mascot, category illustrations or tour photos.

## Responsive Behavior

### Breakpoints

Measured: 375px (turquoise header band, two-column masonry) and 1280px (photo hero, 1140px container, four-across cards). In-between breakpoints are recommendations: three cards across from 768px.

### Touch Targets

Filter chips are 38px and keyword chips 32px; give both 44px of hit area. The search button is 44 x 32px.

### Collapsing Strategy

The desktop hero photo becomes the turquoise header band, the nav row becomes the icon row, and card grids become a two-column masonry.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #26BEC9
- Main text: `{colors.ink}` #212121
- Secondary text: `{colors.sub}` #727272
- Page or main surface: `{colors.canvas}` #FFFFFF
- Other roles: `{colors.primary-button}` #1AB6C1, `{colors.primary-text}` #138184, `{colors.primary-tint}` #F0FAFB, `{colors.light}` #999999, `{colors.placeholder}` #9C9DA0
- Font: Noto Sans TC; see Typography for the full stack and any free substitute.
- Corners: xs 4px, sm 8px, md 12px, lg 16px, sheet 32px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional tours marketplace in Traditional Chinese: a turquoise header band with a white sheet curving over it, a white search pill with a turquoise button, gray keyword chips, a row of category icons, filter chips with the selected one outlined in turquoise, and a two-column masonry of tour cards with photo tags, turquoise star ratings and prices ending in 起. Use gradients for photos. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional tours marketplace in Traditional Chinese: a turquoise header band with a white sheet curving over it, a white search pill with a turquoise button, gray keyword chips, a row of category icons, filter chips with the selected one outlined in turquoise, and a two-column masonry of tour cards with photo tags, turquoise star ratings and prices ending in 起. Use gradients for photos. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out KKday's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-19 from computed styles on the logged-out kkday.com Traditional Chinese home page at 375px and 1280px viewports, light color scheme.
- Product detail pages and checkout were not measured.

## Known Gaps

- Product detail, date picker and checkout pages were not measured.
- Other language editions may differ in fonts.
- Dark mode was not measured.
