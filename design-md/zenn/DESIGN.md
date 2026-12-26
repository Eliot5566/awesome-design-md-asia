---
version: alpha
name: Zenn-design-analysis
description: Japanese publishing platform for engineers. A pale blue page (#ECF5FF) with white rounded tiles, each holding one emoji as the article's cover, sky blue (#3EA8FF) buttons and links, large plain section titles, and a deep navy dark theme.

colors:
  primary: "#3EA8FF"
  primary-strong: "#0A63C9"
  on-primary: "#FFFFFF"
  link: "#0F83FD"
  ink: "#2E2E2E"
  sub: "#65717B"
  muted: "#8F9FAA"
  page: "#ECF5FF"
  border: "#E4EDF4"
  field-border: "#D6E3ED"
  badge: "#FFF3C1"
  on-badge: "#84600C"
  canvas: "#FFFFFF"
  dark:
    canvas: "#081D35"
    tile: "#0B2C53"
    button: "#0868CE"
    on-surface: "#ECF5FF"
    sub: "#A4BCD5"
    muted: "#7A9CC6"
    link: "#3EA8FF"
    badge: "#FFF3C1"

typography:
  section-title:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', sans-serif, 'Segoe UI Emoji'"
    fontSize: 38px
    fontWeight: 700
    lineHeight: 1.5
  article-title-desktop:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', sans-serif, 'Segoe UI Emoji'"
    fontSize: 17px
    fontWeight: 700
    lineHeight: 1.5
  article-title:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', sans-serif, 'Segoe UI Emoji'"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.5
  tab:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', sans-serif, 'Segoe UI Emoji'"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.8
  button:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', sans-serif, 'Segoe UI Emoji'"
    fontSize: 15px
    fontWeight: 600
    lineHeight: 1.4
  body:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', sans-serif, 'Segoe UI Emoji'"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.7
  author:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', sans-serif, 'Segoe UI Emoji'"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.5
  meta:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', sans-serif, 'Segoe UI Emoji'"
    fontSize: 11.5px
    fontWeight: 400
    lineHeight: 1.5
  tag:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', sans-serif, 'Segoe UI Emoji'"
    fontSize: 11px
    fontWeight: 400
    lineHeight: 1.5

rounded:
  xs: 2px
  sm: 10px
  tile: 14px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 14px
  lg: 16px
  xl: 30px
  section: 48px
  page-margin: 14px

components:
  page:
    backgroundColor: "{colors.page}"
    textColor: "{colors.ink}"
  header:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.tab}"
    height: 62px
  tab:
    textColor: "{colors.sub}"
    typography: "{typography.tab}"
  tab-active:
    textColor: "{colors.ink}"
    typography: "{typography.tab}"
  login-button:
    backgroundColor: "{colors.primary-strong}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    height: 36px
  measured-blue:
    backgroundColor: "{colors.primary}"
  search-field:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    height: 32px
  field-outline:
    backgroundColor: "{colors.field-border}"
  emoji-tile:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.tile}"
    height: 92px
  section-title:
    textColor: "{colors.ink}"
    typography: "{typography.section-title}"
  article-title:
    textColor: "{colors.ink}"
    typography: "{typography.article-title}"
  author:
    textColor: "{colors.ink}"
    typography: "{typography.author}"
  publication-joiner:
    textColor: "{colors.sub}"
    typography: "{typography.author}"
  meta:
    textColor: "{colors.sub}"
    typography: "{typography.meta}"
  measured-likes:
    textColor: "{colors.muted}"
    typography: "{typography.meta}"
  text-link:
    textColor: "{colors.primary-strong}"
    typography: "{typography.body}"
  measured-link:
    textColor: "{colors.link}"
    typography: "{typography.body}"
  label-outline:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary-strong}"
    typography: "{typography.tag}"
    rounded: "{rounded.xs}"
    height: 20px
  connect-pill:
    backgroundColor: "{colors.badge}"
    textColor: "{colors.on-badge}"
    typography: "{typography.author}"
    rounded: "{rounded.full}"
    height: 30px
  sponsor-strip:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.full}"
    height: 41px
  header-divider:
    backgroundColor: "{colors.border}"
    height: 1px
  dark-page:
    backgroundColor: "{colors.dark.canvas}"
    textColor: "{colors.dark.on-surface}"
  dark-emoji-tile:
    backgroundColor: "{colors.dark.tile}"
    rounded: "{rounded.tile}"
    height: 92px
  dark-login-button:
    backgroundColor: "{colors.dark.button}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    height: 36px
---

# Zenn-inspired design analysis

> Unofficial design analysis written from Zenn's public website (zenn.dev). Not affiliated with, endorsed by, or provided by Classmethod, Inc.. No logos, avatars, article text, sponsor logos or brand artwork are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

Zenn is a place for Japanese engineers to publish articles and books. It looks light and personal for a technical site:

- **One emoji is the cover.** Writers choose an emoji, and it sits large in a white rounded tile. No thumbnails, no stock photos.
- **A pale blue page.** #ECF5FF under a white header, so white tiles stand out without shadows.
- **Sky blue for actions.** #3EA8FF on the login pill and arrows, #0F83FD on text links.
- **Big quiet section titles.** `Tech` and `Ideas` at 38px bold, in near-black.
- **Text sits directly on the page.** Only the emoji has a tile; the title and author have no card around them.

Use this file for writing platforms, docs hubs, newsletters and friendly developer products.

## Colors

### Brand

- **Sky blue (`{colors.primary}`, #3EA8FF):** login button, arrows, labels. White on it is 2.5:1, so this file adds **`{colors.primary-strong}` (#0A63C9)** for buttons and small text: 5.7:1 with white and 5.2:1 on the page.
- **Link (`{colors.link}`, #0F83FD):** text links, 3.3:1 on the pale blue page.
- **Badge (`{colors.badge}`, #FFF3C1)** with brown text (`{colors.on-badge}`, #84600C), 5.1:1.

### Neutrals

- **Ink (`{colors.ink}`, #2E2E2E):** the site sets black at 82%; this is the solid value on white.
- **Sub (`{colors.sub}`, #65717B):** inactive tabs, dates, times. 4.5:1 on the page. **Muted (`{colors.muted}`, #8F9FAA):** like counts, 2.4:1; use `sub` when the number matters.
- **Page (`{colors.page}`, #ECF5FF)**, **header line (`{colors.border}`, #E4EDF4)**, **field outline (`{colors.field-border}`, #D6E3ED)**.

### Dark mode

zenn.dev follows the system dark setting and also has a switch in the header. The page and header become deep navy `{colors.dark.canvas}` (#081D35), emoji tiles a lighter navy `{colors.dark.tile}` (#0B2C53), and text turns the light theme's page color, `{colors.dark.on-surface}` (#ECF5FF, 15.4:1). Secondary text is `{colors.dark.sub}` (#A4BCD5) and counts `{colors.dark.muted}` (#7A9CC6). The login pill darkens to `{colors.dark.button}` (#0868CE, 5.4:1 with white), links use #3EA8FF, and the yellow badge stays the same.

## Typography

### Font Family

System fonts: San Francisco and Hiragino on Apple devices, Meiryo on Windows. Noto Sans JP (SIL OFL) is a good free fallback. The emoji come from the system emoji font, so they look different on each platform; that is part of the design.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.section-title}` | 38px | 700 | 1.5 | Desktop section titles (`Tech`); 30px on phones |
| `{typography.article-title-desktop}` | 17px | 700 | 1.5 | Article titles on desktop |
| `{typography.article-title}` | 16px | 700 | 1.5 | Article titles on phones |
| `{typography.tab}` | 16px | 600 | 1.8 | Header tabs; 15px on phones |
| `{typography.button}` | 15px | 600 | 1.4 | Login button; 13.5px on phones |
| `{typography.body}` | 14px | 400 | 1.7 | Dates, links under a list |
| `{typography.author}` | 12px | 400 | 1.5 | Author and publication |
| `{typography.meta}` | 11.5px | 400 | 1.5 | Time and likes |
| `{typography.tag}` | 11px | 400 | 1.5 | Outlined label |

### Principles

- Titles are bold at 16 to 17px with a 1.5 line height. They are the only bold text in the list.
- Type grows slightly from phone to desktop (about 7%).
- Author, publication, time and likes are all 11.5 to 12px.

### CJK Font Stacks

Follow [typography/ja.md](../../typography/ja.md). Set `lang="ja"` so kanji use Japanese glyph forms.

### Line Breaking & Punctuation

- Clamp titles to three lines.
- Join author and publication with a small gray `in`.
- Use relative time: `1日前`, `23時間前`.

## Layout

### Spacing System

Loose. 14px margins on phones, about 32px between rows on desktop, 48px before a section.

### Grid & Container

Measured at 375px on the home page:

- **Header (62px, white):** the logo, search, theme switch and a 68 x 32px login pill; then a 45px tab row with a 2px near-black underline and a link on the right.
- **Event band:** a 72px tile, an outlined label, title and dates, then a centered text link.
- **Section head:** a 30px title with a small round help mark, and a white 41px strip with a yellow badge.
- **Articles:** one column; a 76px emoji tile, then 16px, then title, author and time. Rows are about 106px apart.

### Desktop Layout

Measured at 1280px:

- **Header:** 1120px wide (x 73 to 1193) with a 280 x 32px search field and an 80 x 36px login pill.
- **Content:** 880px, from x 193 to 1073.
- **Articles:** two columns 466px apart; each has a 92px emoji tile, a 16px gap and about 306px of text. Rows are about 124px apart.
- **Section head:** a 38px title on the left and the sponsor strip on the right.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Generous. The pale page shows between every item, and there are no lines between articles.

## Elevation & Depth

None on the home page. Contrast comes from white on pale blue, or lighter navy on navy.

## Shapes

- 14px on emoji and event tiles.
- Full pills for buttons and strips.
- 10px on the search field, 2px on the outlined label.

## Motion & Micro-interaction

Not measured. Recommended: 150ms color changes and no movement in lists; honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Writers speak for themselves.** The interface uses one-word section titles: `Tech`, `Ideas`.
- **Short links with an arrow:** `イベントをもっと見る →`.
- **A light tone** without exclamation marks.

## Components

### Article Row

`emoji-tile` with the emoji at about 45% of its width, `article-title`, a small avatar, `author`, `meta`. If the writer posts for a company, the company icon sits behind the avatar.

### Section Head

`section-title`, a round help mark, and optionally `sponsor-strip` with `connect-pill`.

### Tabs

`tab` and `tab-active` with a 2px underline in ink, not blue.

### Login Pill

`login-button` in the header; `dark-login-button` in the dark theme.

## Do's and Don'ts

- Do give every article one emoji
- Do leave titles and authors directly on the page without a card
- Do support the navy dark theme with the measured values
- Don't replace the emoji with photos or generated covers
- Don't use pure gray or pure black in the dark theme
- Don't use Zenn's logo or real articles

## Responsive Behavior

### Breakpoints

Measured: 375px and 1280px. In-between is a recommendation: two columns from 768px.

### Touch Targets

The login pill is 32px tall on phones; give it 44px of hit area. Whole rows should be tappable.

### Collapsing Strategy

Two columns become one, the emoji tile shrinks from 92 to 76px, and search becomes an icon.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #3EA8FF
- Main text: `{colors.ink}` #2E2E2E
- Secondary text: `{colors.sub}` #65717B
- Page or main surface: `{colors.page}` #ECF5FF
- Other roles: `{colors.primary-strong}` #0A63C9, `{colors.link}` #0F83FD, `{colors.muted}` #8F9FAA, `{colors.border}` #E4EDF4, `{colors.field-border}` #D6E3ED
- Font: Hiragino Kaku Gothic ProN; see Typography for the full stack and any free substitute.
- Corners: xs 2px, sm 10px, tile 14px, full 9999px
- Dark mode (measured): `{colors.dark.canvas}` #081D35, `{colors.dark.tile}` #0B2C53, `{colors.dark.button}` #0868CE, `{colors.dark.on-surface}` #ECF5FF, `{colors.dark.sub}` #A4BCD5, `{colors.dark.muted}` #7A9CC6, `{colors.dark.link}` #3EA8FF, `{colors.dark.badge}` #FFF3C1

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional Japanese technical writing platform: a white header with a theme switch and a blue login pill, two text tabs, an event row, a large "Tech" section title with a pill strip, and five articles, each with one emoji in a white rounded tile, a bold title, writer, publication, time and likes, on a pale blue page. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional Japanese technical writing platform: a white header with a theme switch and a blue login pill, two text tabs, an event row, a large "Tech" section title with a pill strip, and five articles, each with one emoji in a white rounded tile, a bold title, writer, publication, time and likes, on a pale blue page. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Zenn's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-26 from computed styles on the logged-out zenn.dev home page at 375px and 1280px viewports, light color scheme, and at 375px with a dark color scheme.
- Solid ink is calculated from the measured opacity.

## Known Gaps

- Article pages, books and the editor were not measured.
- The login button looked faded in the screenshots, so its color comes from the computed style.
