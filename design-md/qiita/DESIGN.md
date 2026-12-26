---
version: alpha
name: Qiita-design-analysis
description: Japan's knowledge-sharing site for engineers. Pale gray page (#F5F6F6), white 8px cards, black text at two opacities, a deep green (#357A00) for buttons and the active tab, square gray tags, and bold 20px article titles in a wide reading column.

colors:
  primary: "#357A00"
  brand: "#55C500"
  on-primary: "#FFFFFF"
  ink: "#212121"
  sub: "#666666"
  link: "#2C6897"
  event: "#BD0505"
  outline: "#494B4B"
  page: "#F5F6F6"
  fill: "#EDEEEE"
  border: "#E0E0E0"
  canvas: "#FFFFFF"

typography:
  article-title:
    fontFamily: "YakuHanJPs, -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', 'Noto Sans JP', Meiryo, sans-serif"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.4
  heading:
    fontFamily: "YakuHanJPs, -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', 'Noto Sans JP', Meiryo, sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.5
  body:
    fontFamily: "YakuHanJPs, -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', 'Noto Sans JP', Meiryo, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
  tab:
    fontFamily: "YakuHanJPs, -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', 'Noto Sans JP', Meiryo, sans-serif"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.8
  meta-strong:
    fontFamily: "YakuHanJPs, -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', 'Noto Sans JP', Meiryo, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
  date:
    fontFamily: "YakuHanJPs, -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', 'Noto Sans JP', Meiryo, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.5
  label:
    fontFamily: "YakuHanJPs, -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', 'Noto Sans JP', Meiryo, sans-serif"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 1.8
  badge:
    fontFamily: "YakuHanJPs, -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', 'Noto Sans JP', Meiryo, sans-serif"
    fontSize: 10px
    fontWeight: 600
    lineHeight: 1.8

rounded:
  sm: 4px
  md: 8px
  pill: 21px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  xxl: 32px
  page-margin: 16px

components:
  page:
    backgroundColor: "{colors.page}"
    textColor: "{colors.ink}"
  header:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.tab}"
    height: 92px
  brand-mark:
    backgroundColor: "{colors.brand}"
    rounded: "{rounded.sm}"
    height: 30px
  primary-button:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.tab}"
    rounded: "{rounded.md}"
    height: 34px
  outline-button:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.tab}"
    rounded: "{rounded.md}"
    height: 34px
  outline-button-neutral:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.outline}"
    typography: "{typography.tab}"
    rounded: "{rounded.md}"
    height: 34px
  search-field:
    backgroundColor: "{colors.fill}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    height: 37px
  nav-tab:
    textColor: "{colors.sub}"
    typography: "{typography.tab}"
  nav-tab-active:
    textColor: "{colors.ink}"
    typography: "{typography.tab}"
  tab-underline:
    backgroundColor: "{colors.primary}"
    height: 4px
  article-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.meta-strong}"
    rounded: "{rounded.md}"
  article-title:
    textColor: "{colors.ink}"
    typography: "{typography.article-title}"
  author:
    textColor: "{colors.ink}"
    typography: "{typography.meta-strong}"
  date:
    textColor: "{colors.sub}"
    typography: "{typography.date}"
  tag:
    backgroundColor: "{colors.fill}"
    textColor: "{colors.sub}"
    typography: "{typography.meta-strong}"
    rounded: "{rounded.sm}"
    height: 21px
  filter-pill:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.meta-strong}"
    rounded: "{rounded.pill}"
    height: 34px
  event-bar:
    backgroundColor: "{colors.event}"
    textColor: "{colors.on-primary}"
    typography: "{typography.tab}"
    rounded: "{rounded.md}"
    height: 41px
  event-badge:
    backgroundColor: "{colors.event}"
    textColor: "{colors.on-primary}"
    typography: "{typography.badge}"
    rounded: "{rounded.sm}"
    height: 22px
  side-panel:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
  text-link:
    textColor: "{colors.link}"
    typography: "{typography.meta-strong}"
  pill-outline:
    backgroundColor: "{colors.border}"
---

# Qiita-inspired design analysis

> Unofficial design analysis written from Qiita's public website (qiita.com). Not affiliated with, endorsed by, or provided by Qiita Inc.. No logos, avatars, article text, mascots or brand artwork are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

Qiita is where Japanese engineers write down what they learned. The page is a plain list of articles, and the interface stays out of the way:

- **White cards on pale gray.** 8px corners, no borders, no shadows.
- **Two strengths of black.** Titles and names use black at 87%, everything secondary black at 60%.
- **A deep green for actions.** The logo green is bright (#55C500), but buttons and the active tab use #357A00, which is readable with white text.
- **Square gray tags.** Every article shows its topics as 4px gray boxes.
- **Rankings on the side.** Weekly lists of tags and writers with crown icons for the first three.

Use this file for developer communities, knowledge bases, internal wikis and Q&A sites.

## Colors

### Brand

- **Green (`{colors.primary}`, #357A00):** buttons, active tab underline, outlined login button. White on it is 5.3:1.
- **Brand green (`{colors.brand}`, #55C500):** the logo block only. White on it is 2.2:1, too low for text.
- **Event red (`{colors.event}`, #BD0505):** the seasonal Advent Calendar bar and badges, 6.5:1 with white. Treat it as a campaign color.
- **Link (`{colors.link}`, #2C6897):** underlined links in side panels, 5.9:1.

### Neutrals

- **Ink (`{colors.ink}`, #212121):** the site sets black at 87%; this is the solid value on white. **Sub (`{colors.sub}`, #666666):** black at 60%, 5.7:1 on white and 4.9:1 on a tag.
- **Page (`{colors.page}`, #F5F6F6)** and **fill (`{colors.fill}`, #EDEEEE)** for tags and the search field.
- **Border (`{colors.border}`, #E0E0E0):** black at 12% on white, around the filter pill.

### Dark mode

Checked on 2026-12-26 at phone width with a dark system setting: the page stays light. This file does not invent a dark palette.

## Typography

### Font Family

System fonts: Segoe UI, San Francisco and Hiragino, with Noto Sans JP behind them. The first name in the stack, **YakuHanJPs** (SIL OFL), is a small web font that holds only half-width Japanese punctuation, so brackets and commas do not leave wide gaps.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.article-title}` | 20px | 600 | 1.4 | Article and event titles |
| `{typography.heading}` | 16px | 600 | 1.5 | Side panel headings |
| `{typography.body}` | 16px | 400 | 1.5 | Side panel text, search field |
| `{typography.tab}` | 14px | 600 | 1.8 | Tabs, buttons |
| `{typography.meta-strong}` | 14px | 400 | 1.5 | Author name, tags, counts |
| `{typography.date}` | 12px | 400 | 1.5 | Dates, user counts |
| `{typography.label}` | 12px | 600 | 1.8 | Small labels, ranking switch |
| `{typography.badge}` | 10px | 600 | 1.8 | Event badge on an article |

### Principles

- Titles are 600, not 700, at 20px with a 1.4 line height.
- Weight and opacity set the order; there is no colored text in a card.
- Tags are the same size as the author name.

### CJK Font Stacks

Follow [typography/ja.md](../../typography/ja.md). Set `lang="ja"` so kanji use Japanese glyph forms.

### Line Breaking & Punctuation

- Load YakuHanJPs first in the stack, or use `font-feature-settings: "palt"` on headings only.
- Titles wrap to as many lines as they need. Engineers put the key detail at the end.
- Keep product names in their original case: `ClaudeCode`, `JavaScript`.

## Layout

### Spacing System

8px base. 24px inside article cards, 16px between them on phones, 32px between desktop columns.

### Grid & Container

Measured at 375px on the home page:

- **Header (93px, white):** the logo, search icon, an outlined `Login` and a filled `Signup` button (34px tall), then a row of 14px tabs that scrolls sideways.
- **Column:** 343px wide with 16px margins.
- **Event block:** a 38px red bar and white cards with a small label, a 20px title and tags.
- **Filter pill (156 x 34px)**, then article cards: a 32px avatar, name and date, title, tags, likes and a stock icon.

### Desktop Layout

Measured at 1280px:

- **Container:** 1200px, from x 32 to 1232, in three columns: 248px, 589px and 300px, 32px apart.
- **Header (92px):** logo on the left, a 320 x 37px gray search field and two buttons on the right; tabs below, starting at the same x as the logo, with a 4px green underline.
- **Left:** a white panel that explains the site to visitors with both buttons, then tag and writer rankings directly on the gray page.
- **Center:** event bar, event cards in a sideways list, filter pill, article cards with the title indented to the author's name.
- **Right:** notices and events.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Comfortable inside cards, with the gray page showing between them.

## Elevation & Depth

None. White on gray is enough to separate cards.

## Shapes

- 8px on cards, fields and buttons.
- 4px on tags and badges.
- 21px pill for the filter, circles for avatars.

## Motion & Micro-interaction

Not measured. Recommended: 150ms color changes and no movement in lists; honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Useful, first person titles** written by members; the interface adds no headlines of its own.
- **Simple verbs:** follow, stock, post.
- **Dates always shown** under the author, in `2026-12-23` form.

## Components

### Article Card

`article-card`: avatar, `author` and `date`, `article-title`, `tag` items, then a like count on the left and a stock icon on the right.

### Tabs

`nav-tab` and `nav-tab-active` with `tab-underline`. The active label is darker, not green.

### Ranking

Rank number with a small crown for the first three, a 32px icon, the name and a gray count. No card behind it.

### Tag

`tag`: gray fill, 4px corners, no outline.

### Event Bar

`event-bar` and `event-badge` in campaign red. Remove them when the event ends.

## Do's and Don'ts

- Do keep cards white, flat and borderless
- Do use the deep green for buttons and the bright green only for the brand mark
- Do show tags on every article
- Don't color titles or author names
- Don't add thumbnails to the article list
- Don't use Qiita's logo, mascot or real articles

## Responsive Behavior

### Breakpoints

Measured: 375px and 1280px. In-between is a recommendation: two columns from 768px, three from 1200px.

### Touch Targets

Header buttons are 34px tall; give them 44px of hit area on phones. Icons are 24px.

### Collapsing Strategy

Side columns drop away on phones and only the center column stays. Search becomes an icon.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #357A00
- Main text: `{colors.ink}` #212121
- Secondary text: `{colors.sub}` #666666
- Page or main surface: `{colors.page}` #F5F6F6
- Other roles: `{colors.brand}` #55C500, `{colors.link}` #2C6897, `{colors.event}` #BD0505, `{colors.outline}` #494B4B, `{colors.fill}` #EDEEEE
- Font: YakuHanJPs; see Typography for the full stack and any free substitute.
- Corners: sm 4px, md 8px, pill 21px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional Japanese developer community: a white header with an outlined login and a filled green sign-up button, text tabs with a green underline, a filter pill, and three flat white article cards with avatar, writer, date, a bold title, square gray tags and a like count. Invent every title. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional Japanese developer community: a white header with an outlined login and a filled green sign-up button, text tabs with a green underline, a filter pill, and three flat white article cards with avatar, writer, date, a bold title, square gray tags and a like count. Invent every title. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Qiita's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-26 from computed styles on the logged-out qiita.com home page at 375px and 1280px viewports. The interface was served in English around Japanese content.
- Solid ink and sub values are calculated from the measured opacities.

## Known Gaps

- Article pages, code blocks and the editor were not measured.
- The home page showed seasonal event blocks; they will not be there all year.
