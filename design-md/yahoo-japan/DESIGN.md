---
version: alpha
name: Yahoo-Japan-design-analysis
description: Japan's most familiar portal. Desktop is a 990px three-column page of blue-bordered boxes, navy text links (#1D3994) and pale blue panels; phones get a white search bar with a bright blue button (#1A75FF), a coral active tab (#FF6673) and bold one-line headlines with small thumbnails.

colors:
  primary: "#1A75FF"
  on-primary: "#FFFFFF"
  primary-text: "#0F62E0"
  search-desktop: "#4070FF"
  link: "#1D3994"
  tab-active: "#FF6673"
  on-tab: "#1F1F1F"
  notice: "#FD3344"
  comment: "#698AC1"
  comment-text: "#4A6DA8"
  ink: "#454545"
  ink-desktop: "#000000"
  sub: "#666666"
  faint: "#919191"
  high: "#EB0013"
  low: "#0A6CFF"
  rank-1: "#F14B43"
  rank-2: "#DD6214"
  rank-3: "#B97904"
  page: "#EEEEEE"
  tab-strip: "#F7F7F7"
  panel: "#E6ECFE"
  panel-soft: "#F1F5FF"
  box-border: "#9EB4DB"
  soft-border: "#BECCEA"
  hairline: "#CEDAF3"
  canvas: "#FFFFFF"

typography:
  headline:
    fontFamily: "'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', Helvetica, sans-serif"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.4
  search-desktop:
    fontFamily: "'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', Helvetica, sans-serif"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1
  link-list:
    fontFamily: "'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', Helvetica, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.3
  tab-phone:
    fontFamily: "'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', Helvetica, sans-serif"
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1
  body-desktop:
    fontFamily: "'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', Helvetica, sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.2
  nav-label:
    fontFamily: "'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', Helvetica, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1
  meta:
    fontFamily: "'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', Helvetica, sans-serif"
    fontSize: 11px
    fontWeight: 400
    lineHeight: 1.2
  micro:
    fontFamily: "'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', Helvetica, sans-serif"
    fontSize: 10px
    fontWeight: 700
    lineHeight: 1.2

rounded:
  none: 0px
  sm: 4px
  pill: 7px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 10px
  lg: 16px
  page-margin: 8px
  column-gap: 10px

components:
  phone-page:
    backgroundColor: "{colors.page}"
    textColor: "{colors.ink}"
  phone-header:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.tab-phone}"
    height: 50px
  search-field:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.sm}"
    height: 41px
  search-button:
    backgroundColor: "{colors.primary-text}"
    textColor: "{colors.on-primary}"
    typography: "{typography.tab-phone}"
    rounded: "{rounded.sm}"
    height: 41px
  phone-tab-strip:
    backgroundColor: "{colors.tab-strip}"
    textColor: "{colors.sub}"
    typography: "{typography.tab-phone}"
    height: 43px
  phone-tab-active:
    backgroundColor: "{colors.tab-active}"
    textColor: "{colors.on-tab}"
    typography: "{typography.tab-phone}"
    height: 43px
  news-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.headline}"
  comment-count:
    textColor: "{colors.comment-text}"
    typography: "{typography.meta}"
  timestamp:
    textColor: "{colors.sub}"
    typography: "{typography.meta}"
  date-pill:
    backgroundColor: "{colors.primary-text}"
    textColor: "{colors.on-primary}"
    typography: "{typography.micro}"
    rounded: "{rounded.pill}"
    height: 14px
  notice-dot:
    backgroundColor: "{colors.notice}"
    rounded: "{rounded.full}"
    size: 12px
  desktop-search-band:
    backgroundColor: "{colors.panel-soft}"
    textColor: "{colors.ink-desktop}"
    typography: "{typography.body-desktop}"
    height: 76px
  desktop-search-button:
    backgroundColor: "{colors.search-desktop}"
    textColor: "{colors.on-primary}"
    typography: "{typography.search-desktop}"
    height: 34px
  service-list:
    backgroundColor: "{colors.panel}"
    textColor: "{colors.link}"
    typography: "{typography.link-list}"
  topic-tab:
    backgroundColor: "{colors.panel}"
    textColor: "{colors.link}"
    typography: "{typography.nav-label}"
    height: 35px
  topic-tab-active:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-desktop}"
    typography: "{typography.nav-label}"
    height: 35px
  topic-link:
    textColor: "{colors.link}"
    typography: "{typography.link-list}"
  box-header:
    backgroundColor: "{colors.panel-soft}"
    textColor: "{colors.link}"
    typography: "{typography.body-desktop}"
    height: 31px
  weather-high:
    textColor: "{colors.high}"
    typography: "{typography.body-desktop}"
  weather-low:
    textColor: "{colors.low}"
    typography: "{typography.body-desktop}"
  rank-first:
    backgroundColor: "{colors.rank-1}"
    textColor: "{colors.ink-desktop}"
    typography: "{typography.meta}"
  rank-second:
    backgroundColor: "{colors.rank-2}"
    textColor: "{colors.ink-desktop}"
    typography: "{typography.meta}"
  rank-third:
    backgroundColor: "{colors.rank-3}"
    textColor: "{colors.ink-desktop}"
    typography: "{typography.meta}"
  box-outline:
    backgroundColor: "{colors.box-border}"
  band-outline:
    backgroundColor: "{colors.soft-border}"
  inner-divider:
    backgroundColor: "{colors.hairline}"
    height: 1px
  measured-blue:
    backgroundColor: "{colors.primary}"
  measured-comment:
    textColor: "{colors.comment}"
    typography: "{typography.meta}"
  measured-date:
    textColor: "{colors.faint}"
    typography: "{typography.meta}"
---

# Yahoo! JAPAN-inspired design analysis

> Unofficial design analysis written from the public Yahoo! JAPAN website (yahoo.co.jp). Not affiliated with, endorsed by, or provided by LY Corporation or Yahoo. No logos, service icons, news photos, headlines or brand artwork are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

Yahoo! JAPAN is the front page of the Japanese web, and it keeps two quite different designs:

- **Desktop is the classic portal.** A fixed 990px page, three columns, square boxes with 1px blue borders, pale blue headers and navy links. Nothing is hidden behind a menu.
- **Phones are a news feed.** Search on top, weather and shortcuts under it, then tabs and bold headlines.
- **Headlines fit one line.** Topic headlines are around a dozen characters, so eight fit in a small box and people can scan them in seconds.
- **Small type, many entrances.** 10 to 14px on desktop, with a list of services always open on the left.

Use this file for portals, intranets, news indexes and dashboards where people return daily and know where things are.

## Colors

### Phone

- **Blue (`{colors.primary}`, #1A75FF):** search outline and button, links, date pills. White on it is 4.1:1; this file adds **`{colors.primary-text}` (#0F62E0, 5.4:1)** for buttons with small labels.
- **Coral (`{colors.tab-active}`, #FF6673):** the active tab, filled. The site uses white text (2.8:1); this file uses near-black (5.8:1).
- **Notice red (`{colors.notice}`, #FD3344):** the dot on the bell and other icons.
- **Ink (`{colors.ink}`, #454545):** the site sets black at 73%; this is the solid value on white, 9.5:1. Secondary text is black at 60% (`{colors.sub}`, #666666, 5.7:1) and dates are black at 43% (`{colors.faint}`, #919191, 3.1:1). Use `sub` for dates.
- **Comment blue (`{colors.comment}`, #698AC1):** comment counts, 3.4:1. **`{colors.comment-text}` (#4A6DA8)** is an added darker value at 5.1:1.
- **Page (`{colors.page}`, #EEEEEE)** and **tab strip (`{colors.tab-strip}`, #F7F7F7)**.

### Desktop

- **Navy links (`{colors.link}`, #1D3994):** every link, without underline, 10.1:1 on white and 8.6:1 on the pale blue panel. Plain text is pure black.
- **Panels:** #E6ECFE for the service list and tab strip, #F1F5FF for the search band and box headers.
- **Borders:** #9EB4DB around boxes, #BECCEA around the search band, #CEDAF3 for lines inside a box.
- **Search button (`{colors.search-desktop}`, #4070FF):** 4.2:1 with white.
- **Weather:** highs #EB0013, lows #0A6CFF.
- **Rank blocks:** #F14B43, #DD6214 and #B97904 for the first three. The site puts white numbers on them; this file uses black (5.8:1, 5.8:1 and 5.7:1).

### Dark mode

Checked on 2026-12-26 at phone width with a dark system setting: the page stays light. This file does not invent a dark palette.

## Typography

### Font Family

Hiragino Kaku Gothic ProN, then Meiryo on Windows. The phone page starts with the system font and Helvetica. The desktop page also loads a small helper font that only shapes the ellipsis. Use Noto Sans JP (SIL OFL) elsewhere.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.headline}` | 16px | 700 | 1.4 | Phone headlines |
| `{typography.search-desktop}` | 15px | 400 | 1 | Desktop search button |
| `{typography.link-list}` | 14px | 400 | 1.3 | Desktop headlines and service list |
| `{typography.tab-phone}` | 14px | 700 | 1 | Phone tabs, login |
| `{typography.body-desktop}` | 13px | 400 | 1.2 | Desktop search tabs, weather |
| `{typography.nav-label}` | 12px | 400 | 1 | Desktop service labels and topic tabs; the active tab is bold |
| `{typography.meta}` | 11px | 400 | 1.2 | Dates, comment counts, sources |
| `{typography.micro}` | 10px | 700 | 1.2 | Phone shortcut labels, area name |

### Principles

- On desktop, headlines are regular weight in navy; bold is kept for the active tab and the box titles.
- On phones, headlines are bold and dark because they are the content.
- Counts and dates are always smaller and lighter than the headline they belong to.

### CJK Font Stacks

Follow [typography/ja.md](../../typography/ja.md). Set `lang="ja"`.

### Line Breaking & Punctuation

- Write topic headlines to fit: about 12 to 15 full-width characters, one line, no period.
- Use a half-width space where a comma would go: `大雪で全線運休 夕方に再開へ`.
- Clamp longer feed titles to three lines on desktop and end with `…`.

## Layout

### Spacing System

Tight. 10px between desktop columns and boxes, 8px margins on phones, about 26px from one headline to the next.

### Grid & Container

Measured at 375px on the home page:

- **Header (50px, white):** logo on the left; login, notes, bell and menu on the right.
- **Search:** a 247 x 41px field with a 2px blue outline joined to a 72px blue button.
- **Weather and shortcuts:** small icons with 10px bold labels, then a sideways row of services.
- **Tabs (43px):** a gray strip with the active tab filled in coral, edge to edge.
- **Headlines:** rows about 61px apart with a 52px square thumbnail, a one-line bold title, and comment count and time under it.

### Desktop Layout

Measured at 1280px:

- **Container:** 990px, centered. Three columns: 170px services, 450px news, 350px account, weather and rankings, with 10px gaps.
- **Top:** a 20px utility row, then the logo in the center with three service icons on each side.
- **Search band (990 x 76px, pale blue):** search types as text links, a 401 x 34px field and a 139 x 34px blue button.
- **Topics box:** nine tabs, 35px tall, the active one white and joined to the box; eight headlines with bullets; a 90 x 60px photo at the right with a caption and source.
- **Service list:** 14px links with small icons, 30px apart.
- **Right column:** a login box, then a weather box split into today and tomorrow.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Whitespace is kept to a minimum on purpose. Boxes and borders give the order, and positions do not move from day to day.

## Elevation & Depth

Flat. Phones use a hairline ring and a very soft shadow (black at 2 to 8%) under the header and tabs. Desktop has none, apart from a tooltip.

## Shapes

- Desktop: square corners everywhere, except 4px on small callouts.
- Phones: 4px on the search field and buttons, 7px on date pills, circles for icon buttons and dots.

## Motion & Micro-interaction

Not measured. Recommended: none on desktop. On phones, swiping between tabs can slide; honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Neutral, compressed headlines** with no exclamation marks.
- **Time stamps on everything:** `12/26(土) 14:50更新`.
- **Ads are labeled** `広告` or `PR` next to the item. Keep that.
- **More links:** `もっと見る` and `トピックス一覧`.

## Components

### Topics Box

`topic-tab` strip with `topic-tab-active`, then `topic-link` rows with a bullet and `comment-count`. A small `NEW` label marks recent items.

### News Row (phone)

`news-row`: 52px thumbnail, title, `comment-count` and `timestamp`, with a 1px divider.

### Search

`search-field` with `search-button` on phones; `desktop-search-band` with `desktop-search-button` on desktop. Desktop corners are square.

### Service List

`service-list`: a pale blue box of icon and link pairs, always open.

### Ranking

A narrow colored block with the rank number at the left edge of each row: `rank-first`, `rank-second`, `rank-third`, then light gray.

## Do's and Don'ts

- Do keep one-line headlines and fixed positions.
- Do use 1px blue borders and pale blue headers on desktop.
- Do keep comment counts and time stamps next to headlines.
- Don't add shadows, large corners or hero images to the desktop page.
- Don't put the coral on desktop; it belongs to the phone tabs.
- Don't use the Yahoo! JAPAN logo, service icons or real headlines.

## Responsive Behavior

### Breakpoints

The site serves separate phone and desktop pages. Measured: 375px and 1280px. For one responsive page, a recommendation: two columns from 768px and three from 1024px.

### Touch Targets

Phone rows are about 61px and tabs 43px. The 10px shortcut labels are small; keep the icon and label in one 44px target.

### Collapsing Strategy

The service list becomes a sideways icon row, topics become full-width rows with thumbnails, and the right column moves into the header (login) and the weather strip.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #1A75FF
- Main text: `{colors.ink}` #454545
- Secondary text: `{colors.sub}` #666666
- Page or main surface: `{colors.page}` #EEEEEE
- Other roles: `{colors.primary-text}` #0F62E0, `{colors.search-desktop}` #4070FF, `{colors.link}` #1D3994, `{colors.tab-active}` #FF6673, `{colors.notice}` #FD3344
- Font: Hiragino Kaku Gothic ProN; see Typography for the full stack and any free substitute.
- Corners: none 0px, sm 4px, pill 7px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional Japanese portal: a header with login and icons, a search bar with a blue button, a weather strip, a row of service icons, filled tabs with the active one in coral, and a list of one-line bold headlines with square thumbnails, comment counts and times. Use gradients for photos and invent every headline. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional Japanese portal: a header with login and icons, a search bar with a blue button, a weather strip, a row of service icons, filled tabs with the active one in coral, and a list of one-line bold headlines with square thumbnails, comment counts and times. Use gradients for photos and invent every headline. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Yahoo! JAPAN's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-26 from computed styles on the logged-out home page (www.yahoo.co.jp and m.yahoo.co.jp) at 375px and 1280px viewports.
- Colors marked as added are not from the site; they are darker versions for small text.

## Known Gaps

- Yahoo! JAPAN News, shopping and other services were not measured.
- Service icons are not described in detail.
