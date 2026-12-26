---
version: alpha
name: Kompas-com-design-analysis
description: Indonesia's leading news site. A black header with white section links, one steady blue (#0F79C6), rounded photo cards on light gray with a dark blue Headline label, small market and weather tickers, Inter throughout, and a real dark theme.

colors:
  primary: "#0F79C6"
  primary-deep: "#0A5388"
  widget: "#0161B8"
  on-primary: "#FFFFFF"
  header: "#000000"
  header-strip: "#202020"
  header-line: "#383838"
  header-field: "#434343"
  alert: "#DC3F3F"
  up: "#0E9F6E"
  up-text: "#0A7D56"
  good-air: "#31C48D"
  ink: "#2A2A2A"
  body: "#414141"
  sub: "#5A5A5A"
  page: "#FFFFFF"
  phone-page: "#F2F2F2"
  card: "#F7F7F7"
  placeholder: "#F0F0F0"
  border: "#D0D0D0"
  hairline: "#E7E7E7"
  dark:
    canvas: "#121212"
    card: "#222222"
    ticker: "#1A1A1A"
    placeholder: "#2A2A2A"
    ink: "#E0E0E0"
    sub: "#A0A0A0"
    label: "#B7B7B7"
    link: "#378FCF"
    border: "#292929"
    hairline: "#1E1E1E"

typography:
  section:
    fontFamily: "Inter, Arial, sans-serif"
    fontSize: 22px
    fontWeight: 700
    lineHeight: 1.3
  headline:
    fontFamily: "Inter, Arial, sans-serif"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.3
  list:
    fontFamily: "Inter, Arial, sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.3
  card:
    fontFamily: "Inter, Arial, sans-serif"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.3
  search:
    fontFamily: "Inter, Arial, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.2
  label:
    fontFamily: "Inter, Arial, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.3
  label-strong:
    fontFamily: "Inter, Arial, sans-serif"
    fontSize: 12px
    fontWeight: 700
    lineHeight: 1.3
  time:
    fontFamily: "Inter, Arial, sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.3
  delta:
    fontFamily: "Inter, Arial, sans-serif"
    fontSize: 10px
    fontWeight: 400
    lineHeight: 1.3

rounded:
  sm: 6px
  md: 8px
  lg: 12px
  xl: 16px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 15px
  xl: 20px
  section: 30px
  page-margin: 15px

components:
  page:
    backgroundColor: "{colors.page}"
    textColor: "{colors.ink}"
  phone-page:
    backgroundColor: "{colors.phone-page}"
    textColor: "{colors.ink}"
  header:
    backgroundColor: "{colors.header}"
    textColor: "{colors.on-primary}"
    typography: "{typography.card}"
    height: 50px
  section-strip:
    backgroundColor: "{colors.header-strip}"
    textColor: "{colors.on-primary}"
    typography: "{typography.card}"
    height: 40px
  header-divider:
    backgroundColor: "{colors.header-line}"
    height: 1px
  header-search:
    backgroundColor: "{colors.header-field}"
    textColor: "{colors.on-primary}"
    typography: "{typography.search}"
    rounded: "{rounded.md}"
    height: 40px
  primary-button:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.card}"
    rounded: "{rounded.md}"
    height: 40px
  notice-dot:
    backgroundColor: "{colors.alert}"
    rounded: "{rounded.full}"
    height: 12px
  widget-head:
    backgroundColor: "{colors.widget}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label-strong}"
    height: 24px
  ticker-card:
    backgroundColor: "{colors.page}"
    textColor: "{colors.sub}"
    typography: "{typography.card}"
    rounded: "{rounded.lg}"
    height: 60px
  ticker-up:
    textColor: "{colors.up-text}"
    typography: "{typography.delta}"
  measured-up:
    backgroundColor: "{colors.up}"
  air-badge:
    backgroundColor: "{colors.good-air}"
    textColor: "{colors.ink}"
    typography: "{typography.label-strong}"
    rounded: "{rounded.sm}"
    height: 28px
  trending-label:
    textColor: "{colors.primary}"
    typography: "{typography.card}"
  trending-link:
    textColor: "{colors.ink}"
    typography: "{typography.card}"
  lead-card:
    backgroundColor: "{colors.card}"
    textColor: "{colors.ink}"
    typography: "{typography.headline}"
    rounded: "{rounded.lg}"
  headline-label:
    backgroundColor: "{colors.primary-deep}"
    textColor: "{colors.on-primary}"
    typography: "{typography.headline}"
    rounded: "{rounded.lg}"
    height: 28px
  story-card:
    textColor: "{colors.ink}"
    typography: "{typography.card}"
  story-section:
    textColor: "{colors.sub}"
    typography: "{typography.label}"
  photo:
    backgroundColor: "{colors.placeholder}"
    rounded: "{rounded.md}"
  popular-title:
    textColor: "{colors.ink}"
    typography: "{typography.section}"
  popular-item:
    textColor: "{colors.ink}"
    typography: "{typography.list}"
  listen-button:
    backgroundColor: "{colors.page}"
    textColor: "{colors.ink}"
    typography: "{typography.card}"
    rounded: "{rounded.md}"
    height: 36px
  body-note:
    textColor: "{colors.body}"
    typography: "{typography.time}"
  card-outline:
    backgroundColor: "{colors.border}"
  list-divider:
    backgroundColor: "{colors.hairline}"
    height: 1px
  dark-page:
    backgroundColor: "{colors.dark.canvas}"
    textColor: "{colors.dark.ink}"
  dark-lead-card:
    backgroundColor: "{colors.dark.card}"
    textColor: "{colors.dark.ink}"
    typography: "{typography.headline}"
    rounded: "{rounded.lg}"
  dark-ticker-card:
    backgroundColor: "{colors.dark.ticker}"
    textColor: "{colors.dark.sub}"
    typography: "{typography.card}"
    rounded: "{rounded.lg}"
    height: 60px
---

# Kompas.com-inspired design analysis

> Unofficial design analysis written from Kompas.com's public website (kompas.com). Not affiliated with, endorsed by, or provided by Kompas.com or KG Media. No logos, news photos, headlines, campaign banners or brand artwork are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

Kompas.com is one of Indonesia's largest news sites. It is modern and card based, with a serious black header:

- **A black header.** Logo, icons and white section links on black, on phones and desktop alike.
- **One blue.** #0F79C6 for the subscribe button and labels, with a deeper #0A5388 for the `Headline` tag.
- **Rounded photo cards.** 12px on the lead card, 8px on small photos.
- **Useful tickers.** Gold price, weather, air quality and prayer times in small cards near the top.
- **Inter everywhere,** at 600 for titles and 400 for the rest.

Use this file for news sites, business media, sports portals and corporate blogs, above all when a dark theme is needed.

## Colors

### Brand

- **Blue (`{colors.primary}`, #0F79C6):** subscribe button, `Trending:` label, links. White on it is 4.5:1.
- **Deep blue (`{colors.primary-deep}`, #0A5388):** the `Headline` tag, 8.0:1 with white. **Widget blue (`{colors.widget}`, #0161B8):** the thin title bar above the tickers.
- **Alert (`{colors.alert}`, #DC3F3F):** notification dots and `NEW`.

### Tickers

- **Up (`{colors.up}`, #0E9F6E):** price gains, 3.3:1; at 10px use **`{colors.up-text}` (#0A7D56)**, an added darker green at 5.1:1. Always print the plus or minus sign.
- **Good air (`{colors.good-air}`, #31C48D):** the air quality badge. Use dark text on it (6.4:1).

### Neutrals

- **Header:** black with a #383838 line and a #434343 search field; the phone section strip is #202020.
- **Ink (`{colors.ink}`, #2A2A2A)**, **body (`{colors.body}`, #414141)**, **sub (`{colors.sub}`, #5A5A5A)**, 6.8:1 on white.
- **Card (`{colors.card}`, #F7F7F7)**, **placeholder (`{colors.placeholder}`, #F0F0F0)**, **borders** #D0D0D0 and #E7E7E7.

### Dark mode

kompas.com follows the system dark setting. The page turns `{colors.dark.canvas}` (#121212), the lead card `{colors.dark.card}` (#222222) and tickers `{colors.dark.ticker}` (#1A1A1A) with `{colors.dark.border}` (#292929) outlines. Titles are `{colors.dark.ink}` (#E0E0E0, 14.1:1), ticker text `{colors.dark.sub}` (#A0A0A0) and section names `{colors.dark.label}` (#B7B7B7). Blue text lightens to `{colors.dark.link}` (#378FCF, 5.3:1), while the `Headline` tag, the widget bar and the black header stay the same.

## Typography

### Font Family

**Inter** (SIL OFL) for everything. Indonesian uses the basic Latin alphabet, so no extra subset is needed.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.section}` | 22px | 700 | 1.3 | Section titles (`Terpopuler`) |
| `{typography.headline}` | 18px | 600 | 1.3 | Lead headline, headline label |
| `{typography.list}` | 16px | 600 | 1.3 | Numbered popular stories, temperature |
| `{typography.card}` | 14px | 600 | 1.3 | Titles on small cards, section links, buttons |
| `{typography.search}` | 16px | 400 | 1.2 | Header search field |
| `{typography.label}` | 12px | 400 | 1.3 | Section name, ticker labels, byline |
| `{typography.label-strong}` | 12px | 700 | 1.3 | Subscribe line |
| `{typography.time}` | 12px | 500 | 1.3 | Time and section under a story |
| `{typography.delta}` | 10px | 400 | 1.3 | Change in a ticker |

### Principles

- 600 for every title, from 14 to 18px; 700 only for section titles at 22px.
- A constant 1.3 line height keeps cards even.
- Section names are written in normal case at 12px, never in capitals.

### CJK Font Stacks

Not applicable; Kompas.com is in Indonesian. Follow [typography/id.md](../../typography/id.md) for numbers, dates and long words.

### Line Breaking & Punctuation

- Set `lang="id"` and allow `hyphens: auto` on narrow cards, because words with prefixes and suffixes get long.
- Clamp card titles to three or four lines.
- Use Indonesian number style: a decimal comma and short forms such as `2,48 jt` (million).

## Layout

### Spacing System

4px base with 15px margins on phones, 15px between small cards and 30px between desktop columns.

### Grid & Container

Measured at 375px on the home page:

- **Header (50px, black):** logo, shop, audio, subscriber and menu icons; then a 40px strip of white 14px section links.
- **Tickers:** a 24px blue bar, then 180 x 60px cards with a small icon, label and value, scrolling sideways.
- **Trending:** a blue label and dark links in one scrolling row.
- **Lead card (345 x 290px):** 12px corners, a 194px photo with the `Headline` tag at the top left, and an 18px headline.
- **Small cards:** 165 x 92px photos with 8px corners, a 14px title and a section name.
- **Popular:** a 22px title and a numbered list with hairlines.

### Desktop Layout

Measured at 1280px:

- **Container:** 1070px, from x 98 to 1168: a 740px main column, a 30px gap and a 300px side column.
- **Header (121px, black):** the first row (74px) has the logo, a 245 x 40px dark gray search field, a 211 x 40px blue button and four icons; the second row (47px) has fifteen white section links.
- **Trending row** across the container, with a round arrow button at the end.
- **Main column:** the ticker group in a 16px outlined box, an audio brief, then headline cards on the left and `Terpopuler` (230px) on the right, numbered in gray circles.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Balanced. Cards keep a 12 to 16px inner margin, and sections are about 30px apart.

## Elevation & Depth

Flat. Cards use a gray fill or a 1px outline instead of a shadow.

## Shapes

- 12px on the lead card, tickers and the headline tag; 16px on the ticker group.
- 8px on small photos, buttons and the search field; circles for arrows and numbers.

## Motion & Micro-interaction

Not measured. Recommended: 150ms color changes and no movement in lists; honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Clear, complete headlines** in Indonesian title case.
- **Service information first:** weather, prices and prayer times sit above the news.
- **Time and section** close every story: `Tren · 12 menit lalu`.

## Components

### Lead Card

`lead-card` with a 16:9 `photo`, a `headline-label` at the top left and an 18px headline.

### Story Card

`photo`, `story-card` title and `story-section` name.

### Ticker

`widget-head` above `ticker-card` items; `ticker-up` for a gain.

### Popular List

`popular-title`, then numbered `popular-item` rows with a `list-divider`.

### Header

`header`, `section-strip`, and `header-search` with `primary-button` on desktop.

## Do's and Don'ts

- Do keep the header black in both themes
- Do give each photo card one label at most
- Do switch every surface to the measured dark values together
- Don't add shadows to cards
- Don't use the deep blue tag for anything but the lead story
- Don't use the Kompas logo, photos or stories

## Responsive Behavior

### Breakpoints

Measured: 375px and 1280px. In-between is a recommendation: one column with a two-card grid from 600px, side column from 1100px.

### Touch Targets

Section links are 40px tall; header icons are 24px and need 44px of hit area.

### Collapsing Strategy

The two header rows stay but shorten, search becomes an icon, the side column goes to the end, and tickers scroll sideways.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #0F79C6
- Main text: `{colors.ink}` #2A2A2A
- Secondary text: `{colors.sub}` #5A5A5A
- Page or main surface: `{colors.page}` #FFFFFF
- Other roles: `{colors.primary-deep}` #0A5388, `{colors.widget}` #0161B8, `{colors.header}` #000000, `{colors.header-strip}` #202020, `{colors.header-line}` #383838
- Font: Inter; see Typography for the full stack and any free substitute.
- Corners: sm 6px, md 8px, lg 12px, xl 16px, full 9999px
- Dark mode (measured): `{colors.dark.canvas}` #121212, `{colors.dark.card}` #222222, `{colors.dark.ticker}` #1A1A1A, `{colors.dark.placeholder}` #2A2A2A, `{colors.dark.ink}` #E0E0E0, `{colors.dark.sub}` #A0A0A0, `{colors.dark.label}` #B7B7B7, `{colors.dark.link}` #378FCF, `{colors.dark.border}` #292929, `{colors.dark.hairline}` #1E1E1E

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional Indonesian news site: a black header, a dark strip of section links, a blue "Info Hari Ini" bar with ticker cards for gold price and weather, a trending line, a rounded lead card with a "Headline" label, two small story cards and a numbered "Terpopuler" list. Use gradients for photos and invent every headline. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional Indonesian news site: a black header, a dark strip of section links, a blue "Info Hari Ini" bar with ticker cards for gold price and weather, a trending line, a rounded lead card with a "Headline" label, two small story cards and a numbered "Terpopuler" list. Use gradients for photos and invent every headline. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > Line Breaking & Punctuation" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Kompas.com's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-26 from computed styles on the logged-out kompas.com home page at 375px and 1280px viewports, and at 375px with a dark color scheme. Large ads covered parts of the page and are not described.
- The darker green marked as added is not from the site.

## Known Gaps

- Article pages and the subscriber edition were not measured.
- Ads hid parts of the page, so some positions come from element boxes, not from screenshots.
