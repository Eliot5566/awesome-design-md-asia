---
version: alpha
name: Agoda-design-analysis
description: Asia's hotel and travel booking site. White cards with 16px corners and a soft cool shadow on a white page, dark blue-gray text, and one bright blue (#2067DA) for the search pill, selected tabs and sign-in links. Prices are red with a small currency prefix, deal tags are tiny 2px-radius chips in solid green or blue with white text, and green text means a reassuring policy such as free cancellation. Text is set in the system Helvetica stack, mostly 12 to 16px semibold.

colors:
  primary: "#2067DA"
  primary-strong: "#1751AE"
  primary-light: "#5392F9"
  on-primary: "#FFFFFF"
  primary-tint: "#EFF4FC"
  primary-tint-strong: "#E5EFFF"
  ink: "#252C38"
  sub: "#5E6B82"
  border: "#CBD0D7"
  border-soft: "#DDDFE2"
  price: "#C53829"
  deal: "#007E3E"
  on-deal: "#FFFFFF"
  canvas: "#FFFFFF"
  surface: "#F8F7F9"
  footer: "#2A2A2E"

typography:
  hero:
    fontFamily: "'Helvetica Neue', Helvetica, Arial, 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.3
  heading:
    fontFamily: "'Helvetica Neue', Helvetica, Arial, 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.2
  title:
    fontFamily: "'Helvetica Neue', Helvetica, Arial, 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.27
  price:
    fontFamily: "'Helvetica Neue', Helvetica, Arial, 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.27
    fontFeature: "'tnum'"
  button:
    fontFamily: "'Helvetica Neue', Helvetica, Arial, 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.27
  body-strong:
    fontFamily: "'Helvetica Neue', Helvetica, Arial, 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.3
  body:
    fontFamily: "'Helvetica Neue', Helvetica, Arial, 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.3
  caption:
    fontFamily: "'Helvetica Neue', Helvetica, Arial, 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.25
  caption-strong:
    fontFamily: "'Helvetica Neue', Helvetica, Arial, 'PingFang TC', 'Noto Sans TC', sans-serif"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 1.25

rounded:
  xs: 2px
  sm: 4px
  md: 8px
  lg: 16px
  xl: 24px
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
  button-search:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    height: 44px
  button-search-pressed:
    backgroundColor: "{colors.primary-strong}"
  button-text:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    height: 44px
  icon-button:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.full}"
    size: 44px
  page:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
  search-panel:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.lg}"
    padding: 16px
  product-tab:
    textColor: "{colors.sub}"
    typography: "{typography.caption}"
    rounded: "{rounded.xl}"
    height: 24px
  product-tab-active:
    textColor: "{colors.primary}"
    typography: "{typography.caption}"
  property-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.lg}"
  promo-card:
    backgroundColor: "{colors.primary-tint}"
    textColor: "{colors.ink}"
    rounded: "{rounded.lg}"
  section-heading:
    textColor: "{colors.ink}"
    typography: "{typography.heading}"
  property-name:
    textColor: "{colors.ink}"
    typography: "{typography.title}"
  location-text:
    textColor: "{colors.sub}"
    typography: "{typography.caption}"
  price:
    textColor: "{colors.price}"
    typography: "{typography.price}"
  price-currency:
    textColor: "{colors.price}"
    typography: "{typography.caption-strong}"
  tag-deal:
    backgroundColor: "{colors.deal}"
    textColor: "{colors.on-deal}"
    typography: "{typography.caption}"
    rounded: "{rounded.xs}"
  tag-info:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption}"
    rounded: "{rounded.xs}"
  policy-text:
    textColor: "{colors.deal}"
    typography: "{typography.caption}"
  hero-title:
    textColor: "{colors.on-primary}"
    typography: "{typography.hero}"
  body-text:
    textColor: "{colors.ink}"
    typography: "{typography.body}"
  label-strong:
    textColor: "{colors.ink}"
    typography: "{typography.body-strong}"
  field:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    height: 56px
  field-outline:
    backgroundColor: "{colors.border}"
    height: 1px
  divider:
    backgroundColor: "{colors.border-soft}"
  tab-indicator:
    backgroundColor: "{colors.primary}"
    height: 2px
  link-accent:
    textColor: "{colors.primary-light}"
  chip-selected:
    backgroundColor: "{colors.primary-tint-strong}"
    textColor: "{colors.primary-strong}"
    rounded: "{rounded.full}"
  footer:
    backgroundColor: "{colors.footer}"
    textColor: "{colors.on-primary}"
  surface-band:
    backgroundColor: "{colors.surface}"
  tag-small:
    rounded: "{rounded.sm}"
---

# Agoda-inspired design analysis

> Unofficial design analysis written from Agoda's public website (www.agoda.com, Traditional Chinese edition). Not affiliated with, endorsed by, or provided by Agoda. No logos, photos, illustrations or brand fonts are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

Agoda sells hotel rooms, flights and activities across Asia, and its site is built around one search panel and many deal cards. The look is calm and practical:

- **One blue for "search" and "selected".** The big search pill (`搜出好價`, "find a good price"), the selected product tab and the sign-in links are blue (#2067DA). Nothing else uses blue as a fill except small information tags.
- **Cards that float a little.** White cards with 16px corners and a soft, cool-tinted shadow, on a white page.
- **Dark blue-gray text.** Headings and names are #252C38; secondary text is a lighter blue-gray (#5E6B82). Pure black is rare.
- **Red prices, green reassurance.** Prices are a muted red with a small `NT$` before them. Green means good news: deal-percentage tags and the `免費取消` (free cancellation) line.
- **Small, semibold, system type.** Most text is 12 to 16px, a lot of it in weight 600.

Use this file for travel booking, hotel search, deal listing and itinerary screens.

## Colors

### Brand & Accent

- **Agoda blue (`{colors.primary}`, #2067DA):** search button, selected tabs, sign-in and register text, information tags. White on it is 5.2:1.
- **Strong blue (`{colors.primary-strong}`, #1751AE):** a darker step, used here for pressed states and text on light blue tints.
- **Light blue (`{colors.primary-light}`, #5392F9):** occasional accent text.
- **Blue tints (`{colors.primary-tint}` #EFF4FC, `{colors.primary-tint-strong}` #E5EFFF):** backgrounds of activity and promo cards.

### Surface

- **Canvas (`{colors.canvas}`):** page and cards.
- **Surface (`{colors.surface}`, #F8F7F9):** quiet bands.
- **Dark (`{colors.footer}`, #2A2A2E):** one dark band on the page; use it for a footer.

### Text

- **Ink (`{colors.ink}`, #252C38):** headings, property names, body.
- **Sub (`{colors.sub}`, #5E6B82):** locations, inactive tabs, icons, meta. 5.4:1 on white.

### Semantic

- **Price (`{colors.price}`, #C53829):** prices and their currency prefix.
- **Deal green (`{colors.deal}`, #007E3E):** deal tags as a fill with white text (`享低至8折優惠`), and policy text such as `免費取消`.

### Borders

- Inputs and cards use a 1px border of `rgba(94, 107, 130, 0.32)`, the sub color at 32%. `{colors.border}` (#CBD0D7) is its flat equivalent on white.
- `{colors.border-soft}` (#DDDFE2) for dividers.

## Typography

### Font Family

Agoda uses the system stack `"Helvetica Neue", Helvetica, Arial, sans-serif`, so there is no proprietary font to replace. For CJK pages add PingFang TC and Noto Sans TC (Traditional Chinese), Hiragino or Noto Sans JP (Japanese), Apple SD Gothic Neo or Noto Sans KR (Korean), or Noto Sans Thai.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.hero}` | 24px | 700 | 1.3 | White headline over the hero photo |
| `{typography.heading}` | 20px | 600 | 1.2 | Section headings ("曼谷熱門景點") |
| `{typography.title}` | 16px | 600 | 1.27 | Property and activity names |
| `{typography.price}` | 16px | 600 | 1.27 | Price numbers |
| `{typography.button}` | 16px | 600 | 1.27 | Search button, text buttons |
| `{typography.body-strong}` | 14px | 600 | 1.3 | The most common style: labels, card text |
| `{typography.body}` | 14px | 400 | 1.3 | Body |
| `{typography.caption-strong}` | 12px | 600 | 1.25 | Currency prefix, small emphasis |
| `{typography.caption}` | 12px | 400 | 1.25 | Tags, locations, tabs |

Measured section headings scale with the viewport (about 19.8px and 23.6px at 1024px wide); 20px is the rounded value.

### Principles

- Weight 600 does most of the emphasis. Use 700 only for the hero headline.
- Prices: `NT$` at 12px/600, then the number at 16px/600, both red.
- Keep line height tight (about 1.25 to 1.3); this is a list-heavy UI.

### CJK Font Stacks

- Traditional Chinese (the edition measured): add PingFang TC and Noto Sans TC after Helvetica. Follow [typography/zh-tw.md](../../typography/zh-tw.md).
- Thai: add Noto Sans Thai and raise line height to at least 1.5, because Thai stacks vowel and tone marks. Follow [typography/th.md](../../typography/th.md).
- Japanese and Korean editions: follow [typography/ja.md](../../typography/ja.md) or [typography/ko.md](../../typography/ko.md).

### Line Breaking & Punctuation

- Activity and property names often mix scripts (a Chinese description next to an English attraction name). Clamp to two lines.
- Full-width Chinese punctuation in sentences; half-width digits and `NT$` in prices: `NT$ 3,268`.

## Layout

### Spacing System

4px base. Recommended: 16px inside cards, 12 to 16px between cards, 40px between sections.

### Grid & Container

- **Search panel:** product tabs on top (`住宿`, `機票`, `民宿和公寓`, `機票+住宿`, `活動體驗`), then fields for destination, dates and guests, then the full-width blue search pill (490px wide on desktop, 44px tall).
- **Content:** horizontal rows of cards (destinations, properties, activities), about 320px wide on desktop.
- **Mobile (recommended):** single column search panel, horizontally scrolling card rows, 16px margins.

### Desktop Layout

Measured on www.agoda.com/zh-tw/ at a 1024px viewport:

- **Header:** pill text buttons (登入, 註冊) in blue on the right, 44px tall. The wordmark and product links on the left in the preview are recommendations.
- **Hero:** a full-width photo with a white 24px/700 headline, then the white search panel (16px radius, soft shadow): product tabs, fields, and the 44px blue search pill (490px wide). Overlapping the panel onto the photo, as the preview does, is a recommendation.
- **Card rows:** horizontal rows of white cards with 16px corners and the soft shadow, about 320px wide.

See [preview/desktop.html](preview/desktop.html). The four-column card row at 1280px in the preview is a recommendation.

### Whitespace Philosophy

Moderate. The search panel gets room to breathe; card rows are compact.

## Elevation & Depth

Cards use a soft, cool shadow: `0 2px 7px rgba(4, 7, 10, 0.24)`, and smaller elements `0 1px 3px rgba(4, 7, 10, 0.16)`.

## Shapes

- 2px (`{rounded.xs}`) on deal and info tags. This sharp corner is distinctive; keep it.
- 16px (`{rounded.lg}`) on cards and the search panel.
- 24px (`{rounded.xl}`) and pills (`{rounded.full}`) on product tabs, the search button and text buttons.
- 8px (`{rounded.md}`) on fields (recommended).

## Motion & Micro-interaction

Not measured. Recommended: short fades for date pickers and dropdowns, a slight lift on card hover on desktop, and `prefers-reduced-motion` support.

## Voice & Content Strategy

- **Tone:** direct and deal-focused: `搜出好價`, `以優惠價格暢遊全世界`.
- **Social proof:** blue tags such as `過去24小時有140人訂購` (140 people booked in the last 24 hours).
- **Reassurance in green:** `免費取消`.
- **Prices:** `最低 NT$ 195` for "from" prices; `NT$ 3,268` for exact ones.

## Components

### Search Button

`button-search`: full-width blue pill, 44px tall, white 16px/600 label. A smaller 44px circular blue icon button (`icon-button`) is used for compact search.

### Product Tabs

Small pill tabs, 24px tall, 12px text in sub color; the selected tab turns blue (`product-tab-active`).

### Property Card

`property-card`: white, 16px radius, soft shadow, photo on top, then name (`property-name`), location (`location-text`), tags, policy line and price. The order of these lines is recommended; only their styles were measured.

### Tags

- **Deal (`tag-deal`):** green fill, white 12px text, 2px radius: `享低至92折`.
- **Info (`tag-info`):** blue fill, white 12px text, 2px radius: booking counts, `景點熱門活動`.

### Promo Card

`promo-card`: light blue tint, 16px radius, used for activities with a "from" price.

### Text Buttons

`button-text`: pill-shaped, white, blue 16px/600 label, 44px tall, for sign-in and register.

## Do's and Don'ts

- Do keep blue for search, selection and sign-in.
- Do use red only for prices and green only for deals and good policies.
- Do keep tags at a 2px radius and cards at 16px.
- Do use blue-gray text instead of black.
- Don't put more than one blue pill on a screen.
- Don't use the deal green for errors or warnings.

## Responsive Behavior

### Breakpoints

Section heading sizes scale with the viewport on the measured site. Recommended layout breakpoints: single column under 600px, two to three cards per row up to 1024px, four above.

### Touch Targets

The search button and text buttons are 44px tall. Product tabs are only 24px tall; give them more hit area on touch screens.

### Collapsing Strategy

Card rows scroll sideways on mobile. The search panel stacks its fields vertically.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #2067DA
- Main text: `{colors.ink}` #252C38
- Secondary text: `{colors.sub}` #5E6B82
- Page or main surface: `{colors.canvas}` #FFFFFF
- Other roles: `{colors.primary-strong}` #1751AE, `{colors.primary-light}` #5392F9, `{colors.primary-tint}` #EFF4FC, `{colors.primary-tint-strong}` #E5EFFF, `{colors.border}` #CBD0D7
- Font: PingFang TC; see Typography for the full stack and any free substitute.
- Corners: xs 2px, sm 4px, md 8px, lg 16px, xl 24px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional hotel booking app in Traditional Chinese: a hero headline, a search panel with product tabs, destination, dates and guests fields and a search button, then a row of two hotel cards with deal tags, location, free-cancellation line and nightly price in NT$. Use emoji for photos. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional hotel booking app in Traditional Chinese: a hero headline, a search panel with product tabs, destination, dates and guests fields and a search button, then a row of two hotel cards with deal tags, location, free-cancellation line and nightly price in NT$. Use emoji for photos. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Agoda's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-18 from computed styles on www.agoda.com/zh-tw/ (home page, logged out) at a 1024px viewport.
- Property search results, property detail pages and the Agoda app were not measured.

## Known Gaps

- No measurements from search results, room selection or checkout.
- Pressed-state color, field radius, field height and spacing values are recommendations.
- Dark mode was not measured.
