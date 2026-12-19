---
version: alpha
name: Klook-design-analysis
description: Asia's travel activities and experiences marketplace. A white page of photo cards with 12px corners and thin gray borders, near-black text set in the system font, and one bright orange (#FF5B00) for the search outline, the sign-in pill, deal tags and the search button. Ratings sit in small lavender chips with violet text, ranking numbers in beige squares with brown text, and prices are plain bold black with a small gray "from". Headings are semibold, never heavy.

colors:
  primary: "#FF5B00"
  on-primary: "#FFFFFF"
  violet: "#6056D6"
  violet-tint: "#F1EEFA"
  violet-deep: "#4D40CC"
  rank-text: "#845500"
  rank-fill: "#FCF3DE"
  special: "#F44622"
  special-border: "#FBB5A7"
  star: "#FFC102"
  ink: "#212121"
  body: "#333333"
  sub: "#757575"
  muted: "#8A8A8A"
  faint: "#A8A8A8"
  border: "#E0E0E0"
  border-soft: "#EEEEEE"
  surface: "#F5F5F5"
  canvas: "#FFFFFF"
  dark-chip: "#12121C"

typography:
  hero:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 60px
    fontWeight: 600
    lineHeight: 1.32
  section-desktop:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 28px
    fontWeight: 600
    lineHeight: 1.29
  section:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.33
  button:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.5
  card-title:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.29
  price:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.5
    fontFeature: "'tnum'"
  body:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
  caption:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.5
  label:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.32

rounded:
  xs: 2px
  sm: 6px
  md: 8px
  lg: 12px
  xl: 16px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 20px
  xxl: 24px
  section: 40px
  page-margin: 20px

components:
  search-pill:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.sub}"
    typography: "{typography.body}"
    rounded: "{rounded.full}"
    height: 36px
  search-bar-desktop:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    height: 56px
  button-search:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    height: 48px
  button-pill:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label}"
    rounded: "{rounded.full}"
    height: 36px
  app-strip:
    backgroundColor: "{colors.violet-deep}"
    textColor: "{colors.on-primary}"
    height: 65px
  page:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
  section-title:
    textColor: "{colors.ink}"
    typography: "{typography.section}"
  section-title-desktop:
    textColor: "{colors.ink}"
    typography: "{typography.section-desktop}"
  hero-title:
    textColor: "{colors.on-primary}"
    typography: "{typography.hero}"
  category-tile:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.lg}"
  city-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-primary}"
    typography: "{typography.card-title}"
    rounded: "{rounded.xl}"
  activity-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.lg}"
  activity-title:
    textColor: "{colors.ink}"
    typography: "{typography.card-title}"
  activity-location:
    textColor: "{colors.sub}"
    typography: "{typography.caption}"
  price:
    textColor: "{colors.ink}"
    typography: "{typography.price}"
  price-from:
    textColor: "{colors.muted}"
    typography: "{typography.caption}"
  price-retail:
    textColor: "{colors.faint}"
    typography: "{typography.caption}"
  tag-deal:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption}"
    rounded: "{rounded.xs}"
  tag-info:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.sub}"
    typography: "{typography.caption}"
    rounded: "{rounded.xs}"
  tag-special:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.special}"
    typography: "{typography.caption}"
    rounded: "{rounded.xs}"
  tag-special-outline:
    backgroundColor: "{colors.special-border}"
    height: 1px
  rating-chip:
    backgroundColor: "{colors.violet-tint}"
    textColor: "{colors.violet}"
    typography: "{typography.caption}"
  rank-index:
    backgroundColor: "{colors.rank-fill}"
    textColor: "{colors.rank-text}"
    typography: "{typography.body}"
  star:
    textColor: "{colors.star}"
  app-rating-chip:
    backgroundColor: "{colors.dark-chip}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.sm}"
  body-text:
    textColor: "{colors.body}"
    typography: "{typography.body}"
  divider:
    backgroundColor: "{colors.border-soft}"
  card-outline:
    backgroundColor: "{colors.border}"
    height: 1px
---

# Klook-inspired design analysis

> Unofficial design analysis written from Klook's public website (www.klook.com, Traditional Chinese edition). Not affiliated with, endorsed by, or provided by Klook Travel Technology. No logos, photos, category icons or brand artwork are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

Klook sells tours, attraction tickets, transport passes and local experiences across Asia. Its site is a catalogue of photos, and the UI stays out of their way:

- **One orange.** Klook orange (#FF5B00) outlines the mobile search pill, fills the sign-in pill, the desktop search button and deal tags such as `國旅卡適用`. Nothing else is orange.
- **Photo cards with thin borders.** Activity cards are white with a 1px #E0E0E0 border and 12px corners; destination cards are full-bleed photos with 16px corners and white text.
- **Small colored chips carry the detail.** Ratings are violet text on lavender (`4.7 / 5`), ranking numbers are brown on beige, info tags are gray, and a special-offer tag is orange-red text on white.
- **Plain prices.** `NT$ 850` in 14px semibold black with a small gray `起` (from), and the retail price struck through in light gray. No red prices.
- **System type, semibold headings.** Weight 600 for headings and titles, 400 for everything else.

Use this file for activity booking, attraction ticket, tour and travel catalogue screens.

## Colors

### Brand & Accent

- **Klook orange (`{colors.primary}`, #FF5B00):** search outline, sign-in pill, desktop search button, deal tags. White on it is 3.1:1, below the 4.5:1 WCAG AA minimum for normal-size text. The site uses it anyway on short button labels and tags; if accessibility matters for your product, use a darker orange or larger, bolder labels.
- **Violet (`{colors.violet}`, #6056D6) on lavender (`{colors.violet-tint}`):** review ratings. A deeper violet (`{colors.violet-deep}`, #4D40CC) fills the "get the app" strip at the top of the mobile page.
- **Rank colors:** brown #845500 text on beige #FCF3DE with a 1px brown border, for numbered lists.
- **Special offer (`{colors.special}`, #F44622):** text with a light red outline (#FBB5A7) for discount tags such as `指定方案享11%折扣`.
- **Star (`{colors.star}`, #FFC102):** rating stars.

### Surface

- **Canvas (`{colors.canvas}`):** page and cards.
- **Surface (`{colors.surface}`, #F5F5F5):** photo placeholders and gray info tags.

### Text

- **Ink (`{colors.ink}`, #212121):** headings, titles, prices.
- **Body (`{colors.body}`, #333333):** body copy.
- **Sub (`{colors.sub}`, #757575):** locations, participant counts, info tags.
- **Muted (`{colors.muted}`, #8A8A8A) and faint (`{colors.faint}`, #A8A8A8):** the `起` after a price and the struck-through retail price.

### Borders

`{colors.border}` (#E0E0E0) on cards, `{colors.border-soft}` (#EEEEEE) for dividers, and #E6E6E6 on desktop category tiles.

## Typography

### Font Family

Klook uses the system stack (`-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial`), so there is nothing proprietary to replace. Add PingFang TC and Noto Sans TC for Traditional Chinese, and the matching Noto Sans family for other CJK editions.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.hero}` | 60px | 600 | 1.32 | Desktop hero headline over the photo |
| `{typography.section-desktop}` | 28px | 600 | 1.29 | Desktop section headings ("想去哪裡玩？") |
| `{typography.section}` | 18px | 600 | 1.33 | Mobile section headings |
| `{typography.button}` | 16px | 500 | 1.5 | Search button |
| `{typography.card-title}` | 14px | 600 | 1.29 | Activity names, two lines |
| `{typography.price}` | 14px | 600 | 1.5 | Prices |
| `{typography.body}` | 14px | 400 | 1.5 | Body, links ("查看更多") |
| `{typography.caption}` | 12px | 400 | 1.5 | Tags, locations, counts |
| `{typography.label}` | 12px | 500 | 1.32 | Category labels, small buttons |

### Principles

- Semibold (600) is the heaviest weight. Do not use 700 or 800.
- Body and captions stay at 14px and 12px on every screen size; only headings grow on desktop.
- Prices are ink, not red, with `起` in small gray after them.

### CJK Font Stacks

- Traditional Chinese (the edition measured): follow [typography/zh-tw.md](../../typography/zh-tw.md).
- Japanese, Korean and Thai editions: follow [typography/ja.md](../../typography/ja.md), [typography/ko.md](../../typography/ko.md) or [typography/th.md](../../typography/th.md).

### Line Breaking & Punctuation

- Activity names mix scripts and brand names (`《Mundo Pixar Experience》高雄`). Clamp to two lines.
- Full-width punctuation in Chinese text, `NT$ 850` with a space after the currency.

## Layout

### Spacing System

4px base. Recommended: 16px inside cards, 12px between cards on mobile, 20px page margins (the measured mobile search pill sits 20px from both edges), 40px between sections.

### Grid & Container

- **Mobile:** a 65px violet app strip, the header with logo and icons, a full-width orange-outlined search pill (335 x 36px), a row of category icons, then horizontally scrolling rows: destination cards (134 x 179px) and activity cards (164px wide).
- **Tablet and desktop:** see Desktop Layout.

### Desktop Layout

Measured at 1280px:

- **Header:** logo, language and currency, links (App, 客服中心, 最近瀏覽, 註冊), and an orange `登入` pill (36px tall, 12px/600).
- **Hero:** a full-width photo carousel about 360px tall. The H1 sits over it at 60px/600 in white, a 16px white subtitle below, then a white search bar (800 x 56px, 12px radius) with an orange 112 x 48px search button (8px radius, white 16px/500).
- **Container:** 1160px.
- **Category tiles:** six in a row, 152 x 94px, 12px radius, 1px #E6E6E6 border, icon over a 12px/500 label.
- **Sections:** 28px/600 headings, then horizontal rows of promo cards (393px), destination cards (197px) and activity cards (295px).

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Photos do the work. Keep cards compact and let section spacing separate the rows.

## Elevation & Depth

Mostly flat with borders. Floating elements use `0 4px 10px rgba(0, 0, 0, 0.14)`.

## Shapes

- 2px (`{rounded.xs}`) on tags.
- 6px (`{rounded.sm}`) on most small controls.
- 8px (`{rounded.md}`) on the desktop search button.
- 12px (`{rounded.lg}`) on activity cards, category tiles and the desktop search bar.
- 16px (`{rounded.xl}`) on destination photo cards.
- Pills (`{rounded.full}`) on the mobile search field and the sign-in and download buttons.
- Rating chips use an asymmetric `8px 3px` radius.

## Motion & Micro-interaction

Carousels slide; nothing else moves. Recommended: short slides, and `prefers-reduced-motion` support.

## Voice & Content Strategy

- **Tone:** upbeat, travel-planning Chinese: `想去哪裡玩？`, `超人氣精選活動`, `訂飯店、找行程，一站搞定！`
- **Reassurance tags:** `現在預訂，明日使用`, `立即確認`.
- **Social proof:** `100K+ 人參加過`, ratings out of 5.
- **Prices:** `NT$ 850 起`, retail price struck through after `零售價：`.

## Components

### Search

- **Mobile (`search-pill`):** white pill with a 1px orange border, 36px tall, placeholder in gray.
- **Desktop (`search-bar-desktop` + `button-search`):** white bar with 12px corners, orange search button inside on the right.

### Activity Card

`activity-card`: white, 1px #E0E0E0 border, 12px radius. Photo on top with an optional orange deal tag in the corner, then the location (`activity-location`), the two-line name (`activity-title`), gray info tags, a rating chip, the participant count, and the price with `起` and the struck-through retail price.

### Destination Card

`city-card`: a photo with 16px corners and a dark gradient at the bottom, the city name in white and the activity count (`645個活動`) at 12px below it.

### Tags and Chips

- `tag-deal`: orange fill, white 12px, 2px radius.
- `tag-info`: #F5F5F5 fill, gray 12px, 2px radius.
- `tag-special`: orange-red text on white with a light red 1px outline.
- `rating-chip`: violet on lavender.
- `rank-index`: brown on beige, square, for numbered lists.

## Do's and Don'ts

- Do keep orange for search, sign-in and deal tags.
- Do put ratings in violet chips and keep prices black.
- Do use 1px gray borders on cards instead of shadows.
- Don't use weights above 600.
- Don't make prices red or large.
- Don't use Klook's logo, category icons or photos.

## Responsive Behavior

### Breakpoints

Recommended: one horizontally scrolling row per section under 768px, four to six cards per row above 1024px.

### Touch Targets

The mobile search pill is 36px tall; give it at least 44px of hit area. Desktop buttons are 48px tall.

### Collapsing Strategy

The desktop search bar becomes the mobile search pill; category tiles become a row of icons; card rows scroll sideways.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #FF5B00
- Main text: `{colors.ink}` #212121
- Secondary text: `{colors.sub}` #757575
- Page or main surface: `{colors.canvas}` #FFFFFF
- Other roles: `{colors.violet}` #6056D6, `{colors.violet-tint}` #F1EEFA, `{colors.violet-deep}` #4D40CC, `{colors.rank-text}` #845500, `{colors.rank-fill}` #FCF3DE
- Font: PingFang TC; see Typography for the full stack and any free substitute.
- Corners: xs 2px, sm 6px, md 8px, lg 12px, xl 16px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional travel activities app in Traditional Chinese: an app-download strip, header, an orange-outlined search pill, a row of category icons, a "想去哪裡玩？" row of destination photo cards and a "超人氣精選活動" row of two activity cards with tags, rating chip, participant count and price in NT$ with 起. Use gradients and emoji for photos. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional travel activities app in Traditional Chinese: an app-download strip, header, an orange-outlined search pill, a row of category icons, a "想去哪裡玩？" row of destination photo cards and a "超人氣精選活動" row of two activity cards with tags, rating chip, participant count and price in NT$ with 起. Use gradients and emoji for photos. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Klook's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-19 from computed styles on www.klook.com/zh-TW/ (home page, logged out) at 375px and 1280px viewports.
- The Klook app, activity detail pages and checkout were not measured.

## Known Gaps

- No measurements from activity detail, booking or checkout pages.
- Spacing values and breakpoints are recommendations.
- Dark mode was not measured.
