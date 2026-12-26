---
version: alpha
name: Tabelog-design-analysis
description: Japan's restaurant review site. White listings on a warm off-white (#FAF8F5), a thin orange line (#FFAA00) across the top of every page, blue text links (#0066CC), sand-colored borders, and dense restaurant rows where the score, budget, distance from the station and seat calendar can be compared at a glance.

colors:
  primary: "#FFAA00"
  on-primary: "#13131E"
  tab-active: "#FF9600"
  tab-text: "#A85D00"
  link: "#0066CC"
  ink: "#13131E"
  body: "#595960"
  brown: "#463F2D"
  score: "#E10000"
  reserve: "#82AD24"
  sort-active: "#E06650"
  sunday: "#E64C30"
  gold: "#AE9436"
  silver: "#6B6F7D"
  bronze: "#9A6C46"
  chip: "#BEB99B"
  point: "#797152"
  page: "#FAF8F5"
  sand: "#EEECE4"
  field: "#F4F4F4"
  border: "#E0DCCC"
  border-strong: "#D6CEB4"
  control-border: "#E1E1E1"
  canvas: "#FFFFFF"

typography:
  page-title:
    fontFamily: "'Hiragino Sans', 'Hiragino Kaku Gothic ProN', Meiryo, 'Noto Sans JP', Helvetica, Arial, sans-serif"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.4
  list-title:
    fontFamily: "'Hiragino Sans', 'Hiragino Kaku Gothic ProN', Meiryo, 'Noto Sans JP', Helvetica, Arial, sans-serif"
    fontSize: 26px
    fontWeight: 600
    lineHeight: 1.4
  name-desktop:
    fontFamily: "'Hiragino Sans', 'Hiragino Kaku Gothic ProN', Meiryo, 'Noto Sans JP', Helvetica, Arial, sans-serif"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.4
  name:
    fontFamily: "'Hiragino Sans', 'Hiragino Kaku Gothic ProN', Meiryo, 'Noto Sans JP', Helvetica, Arial, sans-serif"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.3
  score:
    fontFamily: "'Hiragino Sans', 'Hiragino Kaku Gothic ProN', Meiryo, 'Noto Sans JP', Helvetica, Arial, sans-serif"
    fontSize: 17px
    fontWeight: 700
    lineHeight: 1
  section:
    fontFamily: "'Hiragino Sans', 'Hiragino Kaku Gothic ProN', Meiryo, 'Noto Sans JP', Helvetica, Arial, sans-serif"
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1
  body-desktop:
    fontFamily: "'Hiragino Sans', 'Hiragino Kaku Gothic ProN', Meiryo, 'Noto Sans JP', Helvetica, Arial, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
  body:
    fontFamily: "'Hiragino Sans', 'Hiragino Kaku Gothic ProN', Meiryo, 'Noto Sans JP', Helvetica, Arial, sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.3
  meta:
    fontFamily: "'Hiragino Sans', 'Hiragino Kaku Gothic ProN', Meiryo, 'Noto Sans JP', Helvetica, Arial, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.4
  calendar:
    fontFamily: "'Hiragino Sans', 'Hiragino Kaku Gothic ProN', Meiryo, 'Noto Sans JP', Helvetica, Arial, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1
  label:
    fontFamily: "'Hiragino Sans', 'Hiragino Kaku Gothic ProN', Meiryo, 'Noto Sans JP', Helvetica, Arial, sans-serif"
    fontSize: 10px
    fontWeight: 700
    lineHeight: 1

rounded:
  xs: 2px
  sm: 3px
  md: 4px
  lg: 6px
  sheet: 15px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 20px
  page-margin: 16px

components:
  page:
    backgroundColor: "{colors.page}"
    textColor: "{colors.body}"
  header:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    height: 48px
  top-line:
    backgroundColor: "{colors.primary}"
    height: 3px
  search-field:
    backgroundColor: "{colors.field}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    height: 45px
  search-button:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.sm}"
    height: 38px
  filter-chip:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.full}"
    height: 35px
  condition-chip:
    backgroundColor: "{colors.chip}"
    textColor: "{colors.ink}"
    typography: "{typography.meta}"
    rounded: "{rounded.full}"
    height: 31px
  tab:
    textColor: "{colors.ink}"
    typography: "{typography.section}"
  tab-active:
    textColor: "{colors.tab-text}"
    typography: "{typography.section}"
  tab-underline:
    backgroundColor: "{colors.tab-active}"
    height: 2px
  ranking-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.meta}"
    rounded: "{rounded.lg}"
  ranking-ribbon-1:
    backgroundColor: "{colors.gold}"
    textColor: "{colors.ink}"
  ranking-ribbon-2:
    backgroundColor: "{colors.silver}"
    textColor: "{colors.canvas}"
  ranking-ribbon-3:
    backgroundColor: "{colors.bronze}"
    textColor: "{colors.canvas}"
  restaurant-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.meta}"
  restaurant-name:
    textColor: "{colors.link}"
    typography: "{typography.name-desktop}"
  restaurant-name-phone:
    textColor: "{colors.ink}"
    typography: "{typography.name}"
  score-ranking:
    textColor: "{colors.score}"
    typography: "{typography.score}"
  score-list:
    textColor: "{colors.ink}"
    typography: "{typography.score}"
  point-badge:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.point}"
    typography: "{typography.label}"
  calendar-cell:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.calendar}"
  calendar-saturday:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.link}"
    typography: "{typography.calendar}"
  calendar-sunday:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.sunday}"
    typography: "{typography.calendar}"
  reserve-button:
    backgroundColor: "{colors.reserve}"
    textColor: "{colors.ink}"
    typography: "{typography.section}"
    rounded: "{rounded.md}"
    height: 44px
  sort-tab-active:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.sort-active}"
    typography: "{typography.section}"
  sidebar-group:
    backgroundColor: "{colors.sand}"
    textColor: "{colors.brown}"
    rounded: "{rounded.md}"
  text-link:
    textColor: "{colors.link}"
    typography: "{typography.body}"
  list-divider:
    backgroundColor: "{colors.border}"
    height: 1px
  badge-outline:
    backgroundColor: "{colors.border-strong}"
  control-outline:
    backgroundColor: "{colors.control-border}"
---

# Tabelog-inspired design analysis

> Unofficial design analysis written from Tabelog's public website (tabelog.com). Not affiliated with, endorsed by, or provided by Kakaku.com, Inc. No logos, restaurant photos, reviews or brand artwork are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

Tabelog (食べログ) is Japan's best-known restaurant review site. People use it to compare, and the design serves that:

- **A thin orange line on top.** 3px on phones and 2px on desktop, #FFAA00, above a white header. Orange returns on the active tab, the desktop search button and the stars in listings.
- **Warm neutrals.** The page is #FAF8F5 and the borders are sand tones (#EEECE4, #E0DCCC, #D6CEB4), so the white listings look like paper.
- **Blue for links.** On desktop restaurant names are #0066CC; on phones they are near-black.
- **A score to two decimals.** 3.18 is an ordinary score and 4.66 is exceptional. Numbers are bold and always sit next to the stars.
- **Everything needed to choose, in the row.** Station and walking distance, cuisine, dinner and lunch budgets, review count, saves, and a seven-day seat calendar.

Use this file for directories, review sites, reservation products and any list that people scan to compare.

## Colors

### Brand and actions

- **Orange (`{colors.primary}`, #FFAA00):** the top line. The desktop search button is an orange close to it with a #F3980A border. White on it is 1.9:1, so this file puts near-black text on it (9.6:1); Tabelog itself uses a white icon.
- **Active tab (`{colors.tab-active}`, #FF9600):** the label and the 2px underline of the selected tab. As text on white it is 2.1:1. This file adds a darker **tab text (`{colors.tab-text}`, #A85D00)** at 4.9:1; keep #FF9600 for the underline.
- **Link blue (`{colors.link}`, #0066CC):** links, and Saturdays in the calendar. 5.5:1 on white.
- **Green (`{colors.reserve}`, #82AD24):** the filled action button (`絞り込む`). Tabelog sets white text on it (2.6:1); this file uses near-black (6.9:1).
- **Sort red (`{colors.sort-active}`, #E06650):** the selected sort tab on desktop, 3.3:1 on white, so keep it bold and add the 1px top border.

### Scores and ranks

- **Score red (`{colors.score}`, #E10000):** scores on ranking cards, 4.9:1. Scores in ordinary rows are near-black.
- **Rank ribbons:** gold #AE9436, silver #6B6F7D, bronze #9A6C46, with a crown and the rank number. White on the gold ribbon is only 2.9:1, so this file uses near-black there (6.2:1).
- **Sunday (`{colors.sunday}`, #E64C30):** Sundays and holidays in the calendar.

### Neutrals

- **Ink (`{colors.ink}`, #13131E)**, **body (`{colors.body}`, #595960, 6.9:1)** and **brown (`{colors.brown}`, #463F2D)** for sidebar headings.
- **Page (`{colors.page}`, #FAF8F5)**, **sand (`{colors.sand}`, #EEECE4)** behind sidebar groups, **field (`{colors.field}`, #F4F4F4)**.
- **Borders:** #EEECE4 inside cards, #E0DCCC between rows, #D6CEB4 around the search bar and badges, #E1E1E1 around filter chips.
- **Selected condition (`{colors.chip}`, #BEB99B):** chips for the conditions already applied. Tabelog uses white text; near-black reads better (9.3:1).

### Dark mode

Checked on 2026-12-26 at desktop width with a dark system setting: the page stays light. This file does not invent a dark palette.

## Typography

### Font Family

The desktop stack starts with Meiryo and Hiragino Sans; the phone stack starts with Helvetica and Arial for digits and falls back to Hiragino Sans. No web font is loaded. Use Noto Sans JP (SIL OFL) where neither system font is present.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.page-title}` | 24px | 700 | 1.4 | Desktop area name (`東京`) |
| `{typography.list-title}` | 26px | 600 | 1.4 | Desktop list heading |
| `{typography.name-desktop}` | 20px | 600 | 1.4 | Restaurant name in a desktop row |
| `{typography.name}` | 16px | 700 | 1.3 | Restaurant name on phones |
| `{typography.score}` | 17px | 700 | 1 | Score on phones and ranking cards; 23px in desktop rows |
| `{typography.section}` | 14px | 700 | 1 | Phone section titles, active tab |
| `{typography.body-desktop}` | 14px | 400 | 1.5 | Desktop description |
| `{typography.body}` | 13px | 400 | 1.3 | Phone description, filter chips |
| `{typography.meta}` | 12px | 400 | 1.4 | Station, distance and cuisine |
| `{typography.calendar}` | 12px | 400 | 1 | Dates in the seat calendar |
| `{typography.label}` | 10px | 700 | 1 | Badges and small labels |

### Principles

- Sizes are small (10 to 16px on phones). Weight and color separate the levels.
- Digits matter most: scores are the largest text in a row after the name.
- Units are smaller than their numbers (`147` at 14px, `人` at about 10px).

### CJK Font Stacks

Follow [typography/ja.md](../../typography/ja.md). Set `lang="ja"` so kanji use Japanese glyph forms.

### Line Breaking & Punctuation

- Restaurant names may include katakana, kanji and Latin; keep them as registered and clamp to one line on phones.
- Join station, distance and cuisine as `駅名 207m / 居酒屋、海鮮`: a half-width slash with spaces, then full-width commas between cuisines.
- Write budgets with a wave dash and full-width yen sign: `￥2,000～￥2,999`.

## Layout

### Spacing System

4px base with 16px phone margins. Row content is tight: 8 to 12px between lines.

### Grid & Container

Measured at 375px on the Tokyo page:

- **Header:** the 3px orange line and a 48px white bar with a centered logo and a login icon on the right.
- **Search:** a 343 x 45px gray field with the area name and a blue `変更` link, then 35px filter chips.
- **Ranking:** a 14px bold title, tabs with a 2px underline, and 152 x 145px cards scrolling sideways. Each has a photo, a 20 x 31px ribbon at the top left, the name in white over the photo, then area, cuisine and score below.
- **Listing:** a full-width white block about 412px tall: name, station and cuisine, three square photos (125px) edge to edge, a two-line description, the score line, budgets, a point badge and the seat calendar (a 36px label column and 44 x 61px day cells).

### Desktop Layout

Measured at 1280px:

- **Container:** 1125px, from x 70 to 1195: a 285px sidebar, a 40px gap and an 800px main column.
- **Header:** the 2px orange line, a small text row, then a 54px bar with the logo and a 975 x 38px search bar holding area, keyword, date, time and party size, ending in a 48px orange button.
- **Sidebar:** a sand box (12px padding) with white 4px panels for area and cuisine, then filter groups for budget, date and room type, ending in a full-width green button.
- **Main:** the area name at 24px with tabs on the right; three 260 x 250px ranking cards with a translucent white caption strip; a warm band with the list heading and condition chips; four sort tabs, 189 x 49px each; then rows with a photo on the left (240px column) and text on the right (560px).

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Dense by design. Groups are separated by borders and by the change from white to off-white, with little empty space.

## Elevation & Depth

Almost flat. The desktop header has `0 2px 2px -1px #EEECE4`, filter groups have a 1px ring at 10% ink, and the phone bottom sheet has `0 -2px 6px rgba(0, 0, 0, 0.3)`.

## Shapes

- 3 to 4px on fields, buttons and panels; 6px on phone ranking cards; 2px on tags.
- Pills only for filter chips and applied conditions.
- 15px top corners on the bottom sheet.
- Photos in listings have square corners.

## Motion & Micro-interaction

Not measured beyond the sideways ranking list. Recommended: no motion on listings, 150ms on sheets, and honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Plain labels:** `空席あり` (seats available), `予算` (budget), `他の検索条件` (more filters), `〜から探す` (search by).
- **Exact numbers:** `139,893件`, `207m`, `3.18`. Never round a score.
- **Disclose promotion:** the default sort is labeled as giving priority to reservable and paying restaurants. Keep that label visible in any similar product.

## Components

### Restaurant Row

`restaurant-row` with `restaurant-name` (blue on desktop) or `restaurant-name-phone`, station and cuisine, photos, description, stars with `score-list`, review count, budgets for dinner (blue moon icon) and lunch (orange sun icon), `point-badge` and the calendar.

### Seat Calendar

Seven `calendar-cell` columns: weekday above the date, then a mark. Saturday uses `calendar-saturday`, Sunday and holidays `calendar-sunday`. Do not rely on the color alone; the weekday is always written.

### Ranking Card

`ranking-card` with a ribbon in the top left corner and `score-ranking` in red.

### Filters

`filter-chip` on phones, sidebar groups and `condition-chip` on desktop.

## Do's and Don'ts

- Do keep the orange line at the top and the warm sand borders.
- Do show station distance, both budgets and the review count in every row.
- Do write scores to two decimals beside the stars.
- Don't enlarge photos at the cost of the facts.
- Don't use pure gray borders; they lose the paper feel.
- Don't use Tabelog's logo, photos or real review text.

## Responsive Behavior

### Breakpoints

Phones get a separate site (s.tabelog.com) and desktop a fixed layout. Measured: 375px and 1280px. For a single responsive page, a recommendation: drop the sidebar into a filter sheet below 1024px.

### Touch Targets

Filter chips are 35px tall and calendar cells 44 x 61px. Give chips 44px of hit area.

### Collapsing Strategy

Sidebar filters become chips and a sheet; the photo moves from the left of the text to a three-photo strip under the name; ranking cards scroll sideways.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #FFAA00
- Main text: `{colors.ink}` #13131E
- Page or main surface: `{colors.page}` #FAF8F5
- Other roles: `{colors.tab-active}` #FF9600, `{colors.tab-text}` #A85D00, `{colors.link}` #0066CC, `{colors.body}` #595960, `{colors.brown}` #463F2D
- Font: Hiragino Sans; see Typography for the full stack and any free substitute.
- Corners: xs 2px, sm 3px, md 4px, lg 6px, sheet 15px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional Japanese restaurant guide to Tokyo: a thin orange line above a white header, a gray area field, filter chips, a "ランキング TOP3" row of photo cards with rank ribbons and red scores, and a listing with name, station distance and cuisine, three photos edge to edge, a two-line description, stars with a two-decimal score, dinner and lunch budgets, and a seven-day seat calendar. Use gradients for photos. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional Japanese restaurant guide to Tokyo: a thin orange line above a white header, a gray area field, filter chips, a "ランキング TOP3" row of photo cards with rank ribbons and red scores, and a listing with name, station distance and cuisine, three photos edge to edge, a two-line description, stars with a two-decimal score, dinner and lunch budgets, and a seven-day seat calendar. Use gradients for photos. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Tabelog's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-26 from computed styles on the logged-out Tokyo page of tabelog.com at 375px and 1280px viewports, light color scheme. On phones a language sheet was open and left unanswered; it did not change the page underneath.
- Restaurant detail pages, reviews and the app were not measured.

## Known Gaps

- The reservation flow and restaurant pages were not measured.
- Stars are images, so their exact colors are not listed.
