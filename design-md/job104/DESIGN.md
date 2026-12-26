---
version: alpha
name: 104-design-analysis
description: Taiwan's job search site. Gray page (#F3F3F3) with white panels, an orange search button (#FF9100) and orange active tabs, blue job titles (#1654B9) with the search keyword picked out in red, and compact rows that state place, experience, education and monthly pay before any description.

colors:
  primary: "#FF9100"
  on-primary: "#292929"
  active: "#FF7800"
  active-text: "#B85000"
  job-title: "#1654B9"
  keyword: "#EA475B"
  keyword-text: "#D62F45"
  fresh: "#008858"
  teal: "#00AFB8"
  ink: "#292929"
  sub: "#7E7E7E"
  sub-text: "#6B6B6B"
  placeholder: "#A9A9A9"
  page: "#F3F3F3"
  promo: "#FFEEDF"
  promo-row: "#FFFAF5"
  border: "#EEEEEE"
  chip-border: "#A9A9A9"
  footer: "#292929"
  canvas: "#FFFFFF"

typography:
  search-button:
    fontFamily: "Arial, 'Microsoft JhengHei', 'PingFang TC', 'Noto Sans TC', Roboto, sans-serif"
    fontSize: 18px
    fontWeight: 700
    lineHeight: 2.33
  job-title:
    fontFamily: "Arial, 'Microsoft JhengHei', 'PingFang TC', 'Noto Sans TC', Roboto, sans-serif"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.75
  fact:
    fontFamily: "Arial, 'Microsoft JhengHei', 'PingFang TC', 'Noto Sans TC', Roboto, sans-serif"
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.43
  company:
    fontFamily: "Arial, 'Microsoft JhengHei', 'PingFang TC', 'Noto Sans TC', Roboto, sans-serif"
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.15
  chip:
    fontFamily: "Arial, 'Microsoft JhengHei', 'PingFang TC', 'Noto Sans TC', Roboto, sans-serif"
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.43
  body:
    fontFamily: "Arial, 'Microsoft JhengHei', 'PingFang TC', 'Noto Sans TC', Roboto, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.43
  small:
    fontFamily: "Arial, 'Microsoft JhengHei', 'PingFang TC', 'Noto Sans TC', Roboto, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.5

rounded:
  sm: 4px
  chip: 20px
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
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    height: 46px
  panel:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
  search-field:
    backgroundColor: "{colors.page}"
    textColor: "{colors.ink}"
    typography: "{typography.job-title}"
    rounded: "{rounded.sm}"
    height: 44px
  search-placeholder:
    backgroundColor: "{colors.page}"
    textColor: "{colors.placeholder}"
    typography: "{typography.job-title}"
  search-button:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.search-button}"
    rounded: "{rounded.sm}"
    height: 46px
  tab:
    textColor: "{colors.ink}"
    typography: "{typography.job-title}"
    height: 48px
  tab-active:
    textColor: "{colors.active-text}"
    typography: "{typography.job-title}"
    height: 48px
  tab-underline:
    backgroundColor: "{colors.active}"
    height: 4px
  filter-pill:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.sub-text}"
    typography: "{typography.chip}"
    rounded: "{rounded.chip}"
    height: 38px
  filter-pill-outline:
    backgroundColor: "{colors.chip-border}"
  sort-active:
    textColor: "{colors.active-text}"
    typography: "{typography.chip}"
  sort-option:
    textColor: "{colors.sub-text}"
    typography: "{typography.chip}"
  job-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.fact}"
  job-row-promoted:
    backgroundColor: "{colors.promo-row}"
    textColor: "{colors.ink}"
    typography: "{typography.fact}"
  job-title:
    textColor: "{colors.job-title}"
    typography: "{typography.job-title}"
  keyword-highlight:
    textColor: "{colors.keyword-text}"
    typography: "{typography.job-title}"
  company-name:
    textColor: "{colors.job-title}"
    typography: "{typography.company}"
  industry:
    textColor: "{colors.sub-text}"
    typography: "{typography.company}"
  benefit-tag:
    backgroundColor: "{colors.page}"
    textColor: "{colors.sub-text}"
    typography: "{typography.chip}"
    rounded: "{rounded.full}"
    height: 24px
  activity-note:
    textColor: "{colors.fresh}"
    typography: "{typography.fact}"
  app-banner:
    backgroundColor: "{colors.promo}"
    textColor: "{colors.ink}"
    typography: "{typography.small}"
    height: 54px
  app-button:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.active-text}"
    typography: "{typography.chip}"
    rounded: "{rounded.sm}"
    height: 32px
  footer-bar:
    backgroundColor: "{colors.footer}"
    textColor: "{colors.canvas}"
    typography: "{typography.small}"
    height: 32px
  row-divider:
    backgroundColor: "{colors.border}"
    height: 1px
  measured-gray:
    textColor: "{colors.sub}"
    typography: "{typography.body}"
  measured-red:
    textColor: "{colors.keyword}"
    typography: "{typography.job-title}"
  teal-link:
    textColor: "{colors.teal}"
    typography: "{typography.body}"
---

# 104-inspired design analysis

> Unofficial design analysis written from the public website of 104 人力銀行 (104.com.tw). Not affiliated with, endorsed by, or provided by 104 Corporation. No logos, mascots, job ads or brand artwork are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

104 is Taiwan's best-known job site. The search page is a working tool:

- **Orange for the action and the active state.** The search button is #FF9100; the active tab, the active sort and the login link are #FF7800.
- **Blue job titles, red keyword.** Titles are #1654B9 bold, and the words that match the search turn #EA475B.
- **Facts before prose.** Under each title: company and industry, then place, experience and education separated by thin rules, then monthly pay.
- **Outlined pills for quick filters.** 38px tall with a gray outline: `年後上班`, `經歷 1 年以下`, `月薪 40,000 元以上`.
- **Green for employer activity.** `3 天內處理過履歷` (handled applications within 3 days) tells people whether applying is worth it.

Use this file for job boards, admin lists, property search and other fact-heavy search results.

## Colors

### Brand

- **Orange (`{colors.primary}`, #FF9100):** the search button. 104 sets white text on it at 2.2:1; this file uses near-black (6.4:1).
- **Active orange (`{colors.active}`, #FF7800):** active tab, active sort, login link. On white it is 2.6:1, so this file adds **`{colors.active-text}` (#B85000, 5.0:1)** for the words and keeps #FF7800 for the underline.
- **Peach (`{colors.promo}`, #FFEEDF):** the app banner. Promoted rows use the same peach at 30%, which is about #FFFAF5 on white.
- **Teal (`{colors.teal}`, #00AFB8):** one campaign link in the header, 2.6:1 on white. Not for body links.

### Listing

- **Title blue (`{colors.job-title}`, #1654B9):** titles and company names, 6.9:1.
- **Keyword red (`{colors.keyword}`, #EA475B):** matched words, 3.7:1 on white. **`{colors.keyword-text}` (#D62F45)** is an added darker red at 4.8:1.
- **Green (`{colors.fresh}`, #008858):** employer activity, 4.5:1.

### Neutrals

- **Ink (`{colors.ink}`, #292929)** for facts and the footer bar.
- **Gray (`{colors.sub}`, #7E7E7E):** counts, inactive sorts, industries, 4.0:1 on white. **`{colors.sub-text}` (#6B6B6B)** is an added darker gray, 5.3:1 on white and 4.8:1 on the page gray.
- **Placeholder (`{colors.placeholder}`, #A9A9A9):** placeholders, dates and pill outlines, 2.3:1 on white, so do not use it for text people must read.
- **Page (`{colors.page}`, #F3F3F3)** also fills search fields and benefit tags. **Border (`{colors.border}`, #EEEEEE)**.

### Dark mode

Checked on 2026-12-26 at desktop width with a dark system setting: the page stays light. This file does not invent a dark palette.

## Typography

### Font Family

Arial first, then Microsoft JhengHei, Roboto and PingFang TC. Latin and digits are therefore Arial on most machines. No web font is loaded; use Noto Sans TC (SIL OFL) where no system font covers Traditional Chinese.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.search-button}` | 18px | 700 | 2.33 | Desktop search button |
| `{typography.job-title}` | 16px | 700 | 1.75 | Job titles, tabs, search field |
| `{typography.fact}` | 14px | 700 | 1.43 | Place, experience, education, pay |
| `{typography.company}` | 14px | 700 | 1.15 | Company name |
| `{typography.chip}` | 14px | 700 | 1.43 | Filter pills, sort options, benefit tags |
| `{typography.body}` | 14px | 400 | 1.43 | Result count, dates, nav |
| `{typography.small}` | 12px | 400 | 1.5 | Banner note, footer |

### Principles

- Three sizes do nearly all the work: 16, 14 and 12px.
- Bold is used widely, for facts as well as titles, so color is what makes a title stand out.
- Pay is written in full: `月薪38,000~68,000元`.

### CJK Font Stacks

Follow [typography/zh-tw.md](../../typography/zh-tw.md). Set `lang="zh-Hant-TW"`.

### Line Breaking & Punctuation

- Clamp titles to one line on desktop and two on phones; long company names end with an ellipsis.
- Separate facts with a thin vertical rule and 8px on each side. Do not use slashes or dots.
- `【】` brackets in titles belong to the employer's text; keep them.

## Layout

### Spacing System

4px base: 16px page margins, 12px inside rows, 8px between pills and tags.

### Grid & Container

Measured at 375px on the job search page:

- **App banner (54px, peach)**, then a 44px header with the menu, logo, bell and login link.
- **Search:** one 343 x 44px gray field with an orange search icon at the end.
- **Tabs (48px):** `AI推薦`, `找工作`, `找公司`, with the filter button on the right.
- **Pills:** 38px tall, 8px apart, scrolling sideways.
- **Count and sort:** `共 1000+ 筆` on the left and `排序` on the right.
- **Rows:** a 64px left column for the date or a recommendation icon and the save star, then the text. Rows are about 188px tall with a 1px divider.

### Desktop Layout

Measured at 1280px:

- **Container:** 960px, from x 160 to 1120. The result list is 716px, then a 24px gap and a 220px side column.
- **Header:** a 46px nav with 14px menus, a centered logo and account icons; below it a 79px search bar with one 796 x 44px gray field divided into keyword, area and job type, and a 140 x 46px orange button; then a 62px row with 56px tabs and pills. The block has the shadow `0 2px 8px rgba(41, 41, 41, 0.2)`.
- **Toolbar:** a white 54px strip with the count, sort options, page selector and a list-density switch.
- **Footer:** a 32px near-black bar fixed to the bottom.

The desktop search returned no results during measurement, so the desktop rows in [preview/desktop.html](preview/desktop.html) follow the phone row and are a recommendation.

### Whitespace Philosophy

Compact. A row is five or six short lines, so four or five jobs fit on a desktop screen.

## Elevation & Depth

- Header block: `0 2px 8px rgba(41, 41, 41, 0.2)`.
- Floating save button: `0 0 8px rgba(0, 0, 0, 0.2)`.
- Rows and panels are flat.

## Shapes

- 4px on fields and buttons, 20px on filter pills, full pills on tags.
- Result panels have square corners.

## Motion & Micro-interaction

Not measured. Recommended: 150ms color changes on tabs and rows, no movement, and honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Direct labels:** `找工作`, `符合度高` (best match), `最近更新`, `經歷不拘` (any experience), `學歷不拘`.
- **Signs of life:** `1 天內聯絡過求職者`, `徵才行為活躍`.
- **Friendly empty state:** a light interjection, then concrete keywords to try as outlined pills.

## Components

### Job Row

`job-row` with `job-title` and `keyword-highlight`, `company-name` and `industry`, facts in `{typography.fact}`, `benefit-tag` pills and an `activity-note` with a small icon. Promoted rows use `job-row-promoted`; add the word `推薦` or `廣告` so the tint is not the only cue.

### Search Bar

`search-field` and `search-button`. On desktop one field holds three parts with thin dividers.

### Filter Pills

`filter-pill` with a 1px `filter-pill-outline`. For a selected pill, use the active orange outline and text (a recommendation; the selected state was not measured).

### Tabs

Bold 16px labels; the active one is orange with a 4px underline as wide as the tab.

## Do's and Don'ts

- Do put place, experience, education and pay in the same order in every row.
- Do highlight the matched keyword in titles.
- Do show when the employer was last active.
- Don't hide the pay behind a click.
- Don't use orange for job titles; it belongs to actions and active states.
- Don't use 104's logo, mascots or real job ads.

## Responsive Behavior

### Breakpoints

Measured: 375px and 1280px. A recommendation in between: hide the side column below 1024px.

### Touch Targets

The search field is 44px and tabs are 48px. Pills are 38px and the save star is small; give both 44px of hit area.

### Collapsing Strategy

The three-part search becomes one keyword field, extra filters move into a `篩選` sheet, and the side column disappears.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #FF9100
- Main text: `{colors.ink}` #292929
- Secondary text: `{colors.sub}` #7E7E7E
- Page or main surface: `{colors.page}` #F3F3F3
- Other roles: `{colors.active}` #FF7800, `{colors.active-text}` #B85000, `{colors.job-title}` #1654B9, `{colors.keyword}` #EA475B, `{colors.keyword-text}` #D62F45
- Font: Microsoft JhengHei; see Typography for the full stack and any free substitute.
- Corners: sm 4px, chip 20px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional Taiwanese job site showing results for "設計師": an app banner, a header, a gray search field, three text tabs with the active one in orange, outlined filter pills, a result count, and job rows with a blue title (keyword in red), company and industry, place, experience and education, monthly pay, benefit tags and a green note about when the employer last handled applications. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional Taiwanese job site showing results for "設計師": an app banner, a header, a gray search field, three text tabs with the active one in orange, outlined filter pills, a result count, and job rows with a blue title (keyword in red), company and industry, place, experience and education, monthly pay, benefit tags and a green note about when the employer last handled applications. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out 104 Job Bank's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-26 from computed styles on the logged-out job search page of 104.com.tw at 375px and 1280px viewports, light color scheme, with the query `設計師`.
- Colors marked as added are not from the site; they are darker versions for small text.

## Known Gaps

- Job detail pages, the application flow and the app were not measured.
- Desktop job rows and selected pills were not measured.
