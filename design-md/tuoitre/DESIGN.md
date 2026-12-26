---
version: alpha
name: Tuoi-Tre-design-analysis
description: One of Vietnam's most read newspapers. A solid red header (#ED1C24), uppercase section links, bold Roboto headlines in near-black with gray summaries, dashed lines between stories, and a three-column desktop front page.

colors:
  primary: "#ED1C24"
  primary-deep: "#C8141B"
  on-primary: "#FFFFFF"
  subscribe: "#5580DF"
  subscribe-text: "#2F5FC4"
  zoom: "#00A5E5"
  zoom-text: "#0077A8"
  ink: "#222222"
  list-ink: "#404040"
  summary: "#565656"
  muted: "#8F8F8F"
  muted-text: "#6F6F6F"
  page: "#FFFFFF"
  fill: "#F2F2F2"
  soft: "#FAFAFC"
  ad-area: "#F7F7F7"
  dash: "#D9D9D9"
  border: "#E2E2E2"

typography:
  headline:
    fontFamily: "Roboto, Helvetica, Arial, sans-serif"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.33
  headline-desktop:
    fontFamily: "Roboto, Helvetica, Arial, sans-serif"
    fontSize: 22px
    fontWeight: 700
    lineHeight: 1.27
  second:
    fontFamily: "Roboto, Helvetica, Arial, sans-serif"
    fontSize: 18px
    fontWeight: 500
    lineHeight: 1.33
  video-title:
    fontFamily: "Roboto, Helvetica, Arial, sans-serif"
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.44
  summary:
    fontFamily: "Roboto, Helvetica, Arial, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
  list:
    fontFamily: "Roboto, Helvetica, Arial, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.43
  button:
    fontFamily: "Roboto, Helvetica, Arial, sans-serif"
    fontSize: 13px
    fontWeight: 500
    lineHeight: 1.54
  weather:
    fontFamily: "Roboto, Helvetica, Arial, sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.38
  author:
    fontFamily: "Roboto, Helvetica, Arial, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.5
  date:
    fontFamily: "Roboto, Helvetica, Arial, sans-serif"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 1
  nav-desktop:
    fontFamily: "Roboto, Helvetica, Arial, sans-serif"
    fontSize: 10.5px
    fontWeight: 500
    lineHeight: 1.7

rounded:
  xs: 3px
  sm: 4px
  md: 8px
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
    backgroundColor: "{colors.page}"
    textColor: "{colors.ink}"
  header:
    backgroundColor: "{colors.primary-deep}"
    textColor: "{colors.on-primary}"
    typography: "{typography.list}"
    height: 52px
  measured-red:
    backgroundColor: "{colors.primary}"
  section-link:
    backgroundColor: "{colors.page}"
    textColor: "{colors.ink}"
    typography: "{typography.list}"
    height: 36px
  section-link-desktop:
    backgroundColor: "{colors.page}"
    textColor: "{colors.ink}"
    typography: "{typography.nav-desktop}"
    height: 34px
  section-link-zoom:
    backgroundColor: "{colors.page}"
    textColor: "{colors.zoom-text}"
    typography: "{typography.list}"
  measured-zoom:
    backgroundColor: "{colors.zoom}"
  headline:
    textColor: "{colors.ink}"
    typography: "{typography.headline}"
  headline-desktop:
    textColor: "{colors.ink}"
    typography: "{typography.headline-desktop}"
  second-headline:
    textColor: "{colors.ink}"
    typography: "{typography.second}"
  summary:
    textColor: "{colors.summary}"
    typography: "{typography.summary}"
  list-headline:
    textColor: "{colors.list-ink}"
    typography: "{typography.list}"
  comment-count:
    textColor: "{colors.primary-deep}"
    typography: "{typography.weather}"
  date-line:
    textColor: "{colors.summary}"
    typography: "{typography.weather}"
  author:
    textColor: "{colors.muted-text}"
    typography: "{typography.author}"
  measured-muted:
    textColor: "{colors.muted}"
    typography: "{typography.author}"
  subscribe-button:
    backgroundColor: "{colors.subscribe-text}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    height: 28px
  measured-subscribe:
    backgroundColor: "{colors.subscribe}"
  topic-pill:
    backgroundColor: "{colors.fill}"
    textColor: "{colors.summary}"
    typography: "{typography.summary}"
    rounded: "{rounded.sm}"
    height: 30px
  feature-panel:
    backgroundColor: "{colors.soft}"
    textColor: "{colors.ink}"
    typography: "{typography.summary}"
    rounded: "{rounded.md}"
  new-badge:
    backgroundColor: "{colors.primary-deep}"
    textColor: "{colors.on-primary}"
    typography: "{typography.author}"
    rounded: "{rounded.sm}"
    height: 11px
  ad-area:
    backgroundColor: "{colors.ad-area}"
  dashed-line:
    backgroundColor: "{colors.dash}"
    height: 1px
  solid-line:
    backgroundColor: "{colors.border}"
    height: 1px
---

# Tuổi Trẻ-inspired design analysis

> Unofficial design analysis written from Tuổi Trẻ's public website (tuoitre.vn). Not affiliated with, endorsed by, or provided by Tuổi Trẻ newspaper. No logos, news photos, headlines, columnist portraits or brand artwork are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

Tuổi Trẻ (Youth) is one of Vietnam's largest newspapers. The site looks like a front page that keeps updating:

- **A solid red header.** #ED1C24 with a white wordmark. On desktop it is a gentle red gradient.
- **Uppercase section links.** Small capitals-only words in one long row on white.
- **Bold headlines, gray summaries.** #222222 at 700, then #565656 at 400.
- **Dashed lines between stories.** They separate items more softly than solid rules.
- **Three columns on desktop.** A narrow list of latest news, the lead story and photos, and a wide right column.

Use this file for newspapers, magazines, corporate newsrooms and content sites in Vietnamese.

## Colors

### Brand

- **Red (`{colors.primary}`, #ED1C24):** header, home icon, comment counts, badges. White on it is 4.3:1, just under AA for small text. This file adds **`{colors.primary-deep}` (#C8141B, 5.8:1)** for bars and small red text.
- **Subscribe blue (`{colors.subscribe}`, #5580DF):** the subscribe button and `Xem tất cả` (see all), 3.7:1 with white. **`{colors.subscribe-text}` (#2F5FC4)** is an added darker blue at 5.9:1.
- **Zoom cyan (`{colors.zoom}`, #00A5E5):** one section link, 2.7:1; `{colors.zoom-text}` (#0077A8) is an added darker value at 4.9:1.

### Neutrals

- **Ink (`{colors.ink}`, #222222)** for headlines, **list ink (`{colors.list-ink}`, #404040)** for the side list, **summary (`{colors.summary}`, #565656)**, 7.3:1.
- **Muted (`{colors.muted}`, #8F8F8F):** column names and authors, 3.2:1. **`{colors.muted-text}` (#6F6F6F)** is an added darker gray at 5.0:1.
- **Fills:** `{colors.fill}` (#F2F2F2) for topic pills, `{colors.soft}` (#FAFAFC) for the feature panel, `{colors.ad-area}` (#F7F7F7) behind ads.
- **Lines:** dashed `{colors.dash}` (#D9D9D9), solid `{colors.border}` (#E2E2E2).

### Dark mode

Checked on 2026-12-26 at desktop width with a dark system setting: the page stays light. This file does not invent a dark palette.

## Typography

### Font Family

**Roboto** (free, with full Vietnamese support), with Helvetica and Arial behind it. Load the Vietnamese subset, or marks such as `ạ`, `ễ` and `ử` come from another font. The phone date line uses Inter.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.headline}` | 24px | 700 | 1.33 | Lead headline on phones |
| `{typography.headline-desktop}` | 22px | 700 | 1.27 | Lead headline on desktop |
| `{typography.second}` | 18px | 500 | 1.33 | Second stories on desktop |
| `{typography.video-title}` | 18px | 700 | 1.44 | Titles of phone sections |
| `{typography.summary}` | 16px | 400 | 1.5 | Summaries under a headline |
| `{typography.list}` | 14px | 500 | 1.43 | Side list headlines, phone section links |
| `{typography.button}` | 13px | 500 | 1.54 | Subscribe button |
| `{typography.weather}` | 13px | 400 | 1.38 | Weather, comment counts |
| `{typography.author}` | 12px | 400 | 1.5 | Author names |
| `{typography.date}` | 12px | 600 | 1 | Date on phones |
| `{typography.nav-desktop}` | 10.5px | 500 | 1.7 | Uppercase section links on desktop |

### Principles

- Three weights: 700 for lead headlines, 500 for lists, 400 for summaries.
- Uppercase is for section links only, never for headlines.
- Leave at least 1.27 line height on bold headlines so stacked marks have room.

### CJK Font Stacks

Not applicable; Tuổi Trẻ is in Vietnamese. Follow [typography/vi.md](../../typography/vi.md) for marks, line height and font support.

### Line Breaking & Punctuation

- Set `lang="vi"`. Vietnamese breaks at spaces, so no special line breaking is needed.
- Use `text-transform: uppercase` for section links; check that the font has marks on capitals.
- Clamp summaries to three lines on phones and five on desktop. Dates are written `Thứ 7, 26-12-2026`.

## Layout

### Spacing System

4 and 8px base. 16px margins on phones, 16px between a photo and its headline, 24px around major blocks.

### Grid & Container

Measured at 375px on the home page:

- **Header (52px, red):** menu, centered white wordmark, account icon.
- **Section links (36px):** 14px medium, uppercase, scrolling sideways after a red home icon.
- **Date line:** the date in bold on the left, temperature on the right.
- **Lead story:** a 24px headline above a 343px wide photo, then a 16px summary; a dashed line closes it.
- **Topic panel:** a soft gray box with 8px corners and outlined topic buttons.
- **Back to top:** a 40px round white button.

### Desktop Layout

Measured at 1280px:

- **Container:** 1100px, from x 83 to 1183, in three columns: 156px, 581px and 300px.
- **Header (76px, red):** wordmark on the left; podcast, video and service links, search, account and a 154 x 28px blue subscribe button on the right.
- **Section row (34px):** twenty uppercase 10.5px links and a menu icon, with a soft shadow below.
- **Left column:** date, weather, columnist boxes and a list of 14px headlines with dashed lines.
- **Center:** the lead photo (372 x 233px) with the headline and summary beside it (193px), then three small photos with 18px headlines.
- **Topic row:** a red label and gray 30px pills that scroll sideways.
- **Below:** a news list beside a 533px feature panel.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Tight, like a printed page. Lines and columns give the order; summaries keep it readable.

## Elevation & Depth

Flat. The section row has a very soft shadow, and nothing else.

## Shapes

- Photos have square corners.
- 4px on buttons and pills, 8px on feature panels, circles for portraits.

## Motion & Micro-interaction

Not measured. Recommended: 150ms color changes and no movement in lists; honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Factual headlines** that give the number or the place.
- **One summary sentence** that adds the detail missing from the headline.
- **Comment counts in red** show which stories people talk about.

## Components

### Lead Story

`headline` or `headline-desktop`, a 16:10 photo and `summary`.

### Side List

`list-headline` items with a dashed line and an optional `comment-count`.

### Section Row

`section-link` or `section-link-desktop`, uppercase, with `section-link-zoom` for one featured section.

### Topic Row

`topic-pill` items after a label.

### Header

`header` with the wordmark in white and `subscribe-button` on desktop.

## Do's and Don'ts

- Do keep headlines above or beside photos, never on top
- Do use dashed lines inside a column and solid lines between blocks
- Do load Vietnamese glyphs for every weight in use
- Don't set headlines in uppercase
- Don't use red for headlines
- Don't use Tuổi Trẻ's wordmark, photos or stories

## Responsive Behavior

### Breakpoints

Measured: 375px and 1280px. In-between is a recommendation: two columns from 768px, three from 1100px.

### Touch Targets

Section links are 36px tall and desktop links only 10.5px; make sure phone links have 44px of hit area.

### Collapsing Strategy

The left list moves under the lead story, the right column goes to the end, and section links scroll sideways.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #ED1C24
- Main text: `{colors.ink}` #222222
- Secondary text: `{colors.muted}` #8F8F8F
- Page or main surface: `{colors.page}` #FFFFFF
- Other roles: `{colors.primary-deep}` #C8141B, `{colors.subscribe}` #5580DF, `{colors.subscribe-text}` #2F5FC4, `{colors.zoom}` #00A5E5, `{colors.zoom-text}` #0077A8
- Font: the system UI font; see Typography for the full stack and any free substitute.
- Corners: xs 3px, sm 4px, md 8px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional Vietnamese newspaper: a solid red header with a white wordmark, uppercase section links, a date and weather line, a lead story with a bold headline, photo and gray summary, two more stories separated by dashed lines with red comment counts, and a soft gray topic panel. Use gradients for photos and invent every headline. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional Vietnamese newspaper: a solid red header with a white wordmark, uppercase section links, a date and weather line, a lead story with a bold headline, photo and gray summary, two more stories separated by dashed lines with red comment counts, and a soft gray topic panel. Use gradients for photos and invent every headline. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > Line Breaking & Punctuation" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Tuổi Trẻ's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-26 from computed styles on the logged-out tuoitre.vn home page at 375px and 1280px viewports. Ads were shown and are not described.
- Darker values marked as added are not from the site.

## Known Gaps

- Article pages, video pages and the subscriber edition were not measured.
- The desktop header gradient was read from a screenshot.
