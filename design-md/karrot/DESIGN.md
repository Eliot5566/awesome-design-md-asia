---
version: alpha
name: Karrot-design-analysis
description: Korea's neighborhood marketplace (당근). A light gray page (#F3F4F5) with white 16px-radius cards and barely-there shadows, pill-shaped search and tabs, square 8px-radius listing photos, and a plain listing text stack (title, bold price, gray neighborhood and time). Carrot orange (#FF6600) is used sparingly for the brand and the app button, a dark slate pill (#2A3038) marks the selected tab, and small tags in orange-on-peach and green flag instant purchase and reserved items.

colors:
  primary: "#FF6600"
  on-primary: "#FFFFFF"
  orange-text: "#E14D00"
  peach: "#FFF2EC"
  reserved: "#079171"
  ink: "#1A1C20"
  sub: "#555D6D"
  slate: "#2A3038"
  page: "#F3F4F5"
  canvas: "#FFFFFF"
  border: "#DBDDE2"
  dark:
    page: "#000000"
    card: "#16171B"
    field: "#1D2025"
    chip: "#2B2E35"
    on-surface: "#F3F4F5"
    sub: "#DCDEE3"
    inverse: "#F3F4F5"
    tag-instant: "#31241F"
    reserved: "#117956"

typography:
  page-title:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Pretendard Variable', Pretendard, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'Noto Sans KR', sans-serif"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.33
  section-title:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Pretendard Variable', Pretendard, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'Noto Sans KR', sans-serif"
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.33
  search:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Pretendard Variable', Pretendard, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'Noto Sans KR', sans-serif"
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.33
  price:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Pretendard Variable', Pretendard, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'Noto Sans KR', sans-serif"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.375
  tab:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Pretendard Variable', Pretendard, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'Noto Sans KR', sans-serif"
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.375
  body:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Pretendard Variable', Pretendard, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'Noto Sans KR', sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.375
  button:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Pretendard Variable', Pretendard, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'Noto Sans KR', sans-serif"
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.36
  chip:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Pretendard Variable', Pretendard, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'Noto Sans KR', sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.36
  meta:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Pretendard Variable', Pretendard, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'Noto Sans KR', sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.38
  tag:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Pretendard Variable', Pretendard, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'Noto Sans KR', sans-serif"
    fontSize: 11px
    fontWeight: 700
    lineHeight: 1.36

rounded:
  xs: 4px
  sm: 8px
  lg: 16px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  card: 18px
  section: 24px
  page-margin: 16px

components:
  page:
    backgroundColor: "{colors.page}"
    textColor: "{colors.ink}"
  card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.lg}"
  button-app:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    height: 36px
  button-dark:
    backgroundColor: "{colors.slate}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    height: 36px
  button-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    height: 36px
  location-pill:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    height: 36px
  search-field:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.search}"
    rounded: "{rounded.full}"
    height: 52px
  service-tabs:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.sub}"
    typography: "{typography.tab}"
    rounded: "{rounded.full}"
    height: 50px
  service-tab-active:
    backgroundColor: "{colors.slate}"
    textColor: "{colors.on-primary}"
    typography: "{typography.tab}"
    rounded: "{rounded.full}"
  keyword-chip:
    backgroundColor: "{colors.page}"
    textColor: "{colors.ink}"
    typography: "{typography.chip}"
    rounded: "{rounded.full}"
    height: 36px
  page-title:
    textColor: "{colors.ink}"
    typography: "{typography.page-title}"
  section-title:
    textColor: "{colors.ink}"
    typography: "{typography.section-title}"
  listing-photo:
    backgroundColor: "{colors.page}"
    rounded: "{rounded.sm}"
  listing-title:
    textColor: "{colors.ink}"
    typography: "{typography.body}"
  listing-price:
    textColor: "{colors.ink}"
    typography: "{typography.price}"
  listing-meta:
    textColor: "{colors.sub}"
    typography: "{typography.meta}"
  tag-instant:
    backgroundColor: "{colors.peach}"
    textColor: "{colors.orange-text}"
    typography: "{typography.tag}"
    rounded: "{rounded.xs}"
  tag-reserved:
    backgroundColor: "{colors.reserved}"
    textColor: "{colors.on-primary}"
    typography: "{typography.tag}"
    rounded: "{rounded.xs}"
  divider:
    backgroundColor: "{colors.border}"
  dark-page:
    backgroundColor: "{colors.dark.page}"
    textColor: "{colors.dark.on-surface}"
  dark-card:
    backgroundColor: "{colors.dark.card}"
    textColor: "{colors.dark.on-surface}"
    rounded: "{rounded.lg}"
  dark-tab-active:
    backgroundColor: "{colors.dark.inverse}"
    textColor: "{colors.dark.card}"
    rounded: "{rounded.full}"
---

# Karrot-inspired design analysis

> Unofficial design analysis written from Karrot's public Korean website (daangn.com). Not affiliated with, endorsed by, or provided by Karrot Market (Danggeun Market Inc.). No logos, carrot mascot, listing photos or brand artwork are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

Karrot (당근, formerly 당근마켓) is where Koreans buy and sell second-hand goods with people in the same neighborhood. The web listings page is calm and friendly:

- **Gray page, white cards.** The page is a light gray (#F3F4F5). Content sits in white cards with 16px corners and a shadow you can barely see.
- **Pills for navigation.** The search field, the service tab bar and the location selector are all full pills. The selected service (`중고거래`) is a dark slate pill with white text.
- **Listings are a photo and three lines.** A square photo with 8px corners, then the title in regular weight, the price in bold, and the neighborhood and time in gray (`서초동 · 6분 전`).
- **Orange is the brand, not the interface.** Carrot orange (#FF6600) is used for the logo and the `앱 다운로드` button. Buttons inside the page are white or slate.
- **Tiny status tags.** `바로구매` (buy now) in orange on peach under the listing, `예약중` (reserved) in white on green over the photo.

Use this file for local marketplaces, classifieds, community boards and neighborhood services.

## Colors

### Brand

- **Carrot orange (`{colors.primary}`, #FF6600):** the app download button and the logo. White text on it is only 2.9:1, below WCAG AA even for large text at regular weight; the site uses 14px bold on a 36px button. For a button people must read, use dark text or the slate button instead.
- **Orange text (`{colors.orange-text}`, #E14D00) on peach (`{colors.peach}`, #FFF2EC):** the `바로구매` tag. 3.6:1, under AA for 11px text. Treat it as a hint and keep the purchase action itself in a button.

### Status

- **Reserved green (`{colors.reserved}`, #079171):** the `예약중` tag on photos. White on it is 4.0:1, below AA for 11px text.

### Neutrals

- **Ink (`{colors.ink}`, #1A1C20):** titles, prices, body.
- **Sub (`{colors.sub}`, #555D6D):** neighborhood and time, unselected tabs. 6.6:1 on white, 6.0:1 on the page gray.
- **Slate (`{colors.slate}`, #2A3038):** the selected tab and the `현재 위치` (current location) button. White on it is 13.3:1.
- **Page (`{colors.page}`, #F3F4F5):** the page and keyword chips.
- **Border (`{colors.border}`, #DBDDE2):** rare; the site draws a 1px `rgba(0, 15, 51, 0.14)` line where it needs one, which is about #DBDDE2 on white.

### Dark mode

daangn.com follows the system dark setting. The page turns pure black (`{colors.dark.page}`), cards and the tab bar become `{colors.dark.card}` (#16171B), and the search field, filter and location buttons `{colors.dark.field}` (#1D2025). Keyword chips are `{colors.dark.chip}` (#2B2E35). Text is `{colors.dark.on-surface}` (#F3F4F5) with secondary text `{colors.dark.sub}` (#DCDEE3). The selected tab and the current-location pill invert to light with dark text. Carrot orange stays #FF6600; the `바로구매` tag sits on a dark brown `{colors.dark.tag-instant}` (#31241F), and the reserved green deepens to `{colors.dark.reserved}` (#117956).

## Typography

### Font Family

`-apple-system, BlinkMacSystemFont, "Pretendard Variable", "Segoe UI", Roboto, "Helvetica Neue", Arial, "Noto Sans", ...`. Apple devices get the system font (SF Pro with Apple SD Gothic Neo for Korean); others get **Pretendard** (SIL OFL). Ship Pretendard if you need the same look everywhere.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.page-title}` | 24px | 700 | 32px | Page title, with a small icon before it |
| `{typography.section-title}` | 18px | 700 | 24px | Card titles (`인기 검색어`) |
| `{typography.search}` | 18px | 400 | 24px | Search input |
| `{typography.price}` | 16px | 700 | 22px | Listing price (`5,500원`) |
| `{typography.tab}` | 16px | 500 | 22px | Service tabs (selected one is 700) |
| `{typography.body}` | 16px | 400 | 22px | Listing titles, one line with ellipsis |
| `{typography.button}` | 14px | 700 | 19px | Buttons and pills |
| `{typography.chip}` | 14px | 500 | 19px | Keyword chips |
| `{typography.meta}` | 13px | 400 | 18px | Neighborhood, time |
| `{typography.tag}` | 11px | 700 | 15px | Status tags |

### Principles

- Only the price is bold in a listing. The title stays regular so the eye lands on the price.
- No letter-spacing anywhere.
- Prices are written with a comma and `원` with no space: `30,000원`.

### CJK Font Stacks

Korean (primary market). Follow [typography/ko.md](../../typography/ko.md).

### Line Breaking & Punctuation

- Listing titles are cut to one line with an ellipsis.
- Meta lines join the neighborhood and time with ` · `.

## Layout

### Spacing System

4px base. 16px page margins on phones, 18px padding inside cards, 18px between listing columns, 16px between cards.

### Grid & Container

- **Mobile (375px):** the logo and an orange `앱 다운로드` button; a 343 x 52px white pill search field; a white pill tab bar of services that scrolls sideways; the page title; a location pill, a slate `현재 위치` pill and a white `필터` button; a white card of popular keywords; then a white card holding a two-column grid of listings with 145px square photos.
- **Tablet and desktop:** see Desktop Layout.

### Desktop Layout

Measured at 1280px on the second-hand listings search page:

- **Container:** 984px wide, centered (148px to 1132px), on the gray page.
- **Header:** the logo, a 509 x 57px white pill search field with an 18px input, and round icon buttons on the right.
- **Service tabs:** a 520 x 50px white pill holding icon-and-label tabs, the selected one a slate pill.
- **Title row:** a 24px bold page title with an icon, then the filter button, location pill and current-location pill.
- **Two columns:** a 600px white card with listings three across (176px square photos, 18px gaps), and a 360px right card with popular keyword chips. Below the listing card, a four-across row (138px) of related listings.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Comfortable. The gray page gives every white card a margin of air, and listings get 18px gaps.

## Elevation & Depth

Two very soft shadows:

- Cards: `0 1px 1px rgba(0, 0, 0, 0.05)`.
- The search pill and tab bar: `0 1px 4px rgba(0, 0, 0, 0.08)`.

Nothing else is raised.

## Shapes

- 16px (`{rounded.lg}`) on white cards.
- 8px (`{rounded.sm}`) on listing photos, the app button and the filter button.
- 4px (`{rounded.xs}`) on status tags.
- Full pills on the search field, tab bar, location buttons and keyword chips.

## Motion & Micro-interaction

Not measured. Recommended: a short press scale on cards and pills; honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Plain, neighborly Korean:** `서초4동 중고거래 검색 결과`, `인기 검색어`, `더보기`.
- **Neighborhood first:** every listing shows the 동 (neighborhood) before the time.
- **Status words, not icons:** `예약중`, `바로구매`.
- Sample content should be ordinary second-hand items with short, casual titles (`우드톤 4단 서랍장`).

## Components

### Search Field

`search-field`: white pill, 52px tall on phones and 57px on desktop, 18px text, search icon on the right, the soft 4px shadow.

### Service Tabs

`service-tabs`: a white pill bar of icon-and-label tabs. `service-tab-active` is a slate pill with white bold text inside it.

### Buttons

- **App (`button-app`):** orange, 36px, 8px radius, 14px bold white.
- **Dark (`button-dark`):** slate pill, 36px.
- **Light (`button-light`):** white, 8px radius, 36px (`필터`).
- **Location (`location-pill`):** white pill with a pin icon and a chevron.

### Listing

`listing-photo` (square, 8px radius, optional `tag-reserved` in its top-left corner), `listing-title`, `listing-price`, `listing-meta`, optional `tag-instant` underneath.

### Keyword Chips

`keyword-chip`: gray pills, 36px tall, 14px/500, inside a white card.

## Do's and Don'ts

- Do keep content in white 16px cards on a light gray page.
- Do use pills for search, tabs and location.
- Do make only the price bold in a listing.
- Don't spread carrot orange across the interface; keep it for the brand and the app button.
- Don't use Karrot's logo, carrot mascot or listing photos.

## Responsive Behavior

### Breakpoints

Measured: 375px (one column, two-column listing grid) and 1280px (984px container, listing card plus side card). In-between breakpoints are recommendations: move the keyword card above the listings under 1024px.

### Touch Targets

Pills and buttons are 36px tall; give them 44px of hit area on touch screens. The search field is 52px.

### Collapsing Strategy

The side card moves above the listings, the tab bar scrolls sideways, and the listing grid drops from three columns to two.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #FF6600
- Main text: `{colors.ink}` #1A1C20
- Secondary text: `{colors.sub}` #555D6D
- Page or main surface: `{colors.page}` #F3F4F5
- Other roles: `{colors.orange-text}` #E14D00, `{colors.peach}` #FFF2EC, `{colors.reserved}` #079171, `{colors.slate}` #2A3038, `{colors.canvas}` #FFFFFF
- Font: Pretendard Variable; see Typography for the full stack and any free substitute.
- Corners: xs 4px, sm 8px, lg 16px, full 9999px
- Dark mode (measured): `{colors.dark.page}` #000000, `{colors.dark.card}` #16171B, `{colors.dark.field}` #1D2025, `{colors.dark.chip}` #2B2E35, `{colors.dark.on-surface}` #F3F4F5, `{colors.dark.sub}` #DCDEE3, `{colors.dark.inverse}` #F3F4F5, `{colors.dark.tag-instant}` #31241F, `{colors.dark.reserved}` #117956

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional neighborhood marketplace in Korean: a header with an orange app-download button, a white pill search field, a pill tab bar with the selected service in dark slate, a page title, location and filter pills, and a white card with a two-column grid of four listings (square photo, title, bold price in 원, neighborhood and time, status tags). Use gradients for photos. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional neighborhood marketplace in Korean: a header with an orange app-download button, a white pill search field, a pill tab bar with the selected service in dark slate, a page title, location and filter pills, and a white card with a two-column grid of four listings (square photo, title, bold price in 원, neighborhood and time, status tags). Use gradients for photos. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Karrot's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-19 from computed styles on the logged-out daangn.com second-hand listings search page (Korean site, default neighborhood) at 375px and 1280px viewports, light color scheme.
- The Karrot app and the listing detail page were not measured.
- Dark mode measured on 2026-12-20 from the same listings page at 375px with the browser set to a dark color scheme.

## Known Gaps

- The mobile app, which most people use, may differ from the website.
- Listing detail, chat and posting flows were not measured.
