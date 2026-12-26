---
version: alpha
name: Cake-design-analysis
description: Taiwan's job and talent platform for tech and startups. Light gray page (#F8F8F8), white panels with 4px corners, one calm green (#13AB67) for titles, links and buttons, gray filter menus, and job cards that list salary, seniority and management duty with small line icons.

colors:
  primary: "#13AB67"
  primary-text: "#0C7A49"
  on-primary: "#FFFFFF"
  tint: "#E6F3EE"
  ink: "#0E0E0F"
  body: "#3F3F42"
  sub: "#626264"
  disabled: "#D1D6D4"
  page: "#F8F8F8"
  control: "#E2E6E4"
  control-soft: "#F0F2F1"
  border: "#D1D6D4"
  hairline: "#E2E6E4"
  canvas: "#FFFFFF"

typography:
  page-title:
    fontFamily: "Inter, Arial, 'PingFang TC', 'Microsoft JhengHei', 'Noto Sans TC', sans-serif"
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.5
  job-title:
    fontFamily: "Inter, Arial, 'PingFang TC', 'Microsoft JhengHei', 'Noto Sans TC', sans-serif"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.5
  company:
    fontFamily: "Inter, Arial, 'PingFang TC', 'Microsoft JhengHei', 'Noto Sans TC', sans-serif"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.43
  button:
    fontFamily: "Inter, Arial, 'PingFang TC', 'Microsoft JhengHei', 'Noto Sans TC', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.71
  body:
    fontFamily: "Inter, Arial, 'PingFang TC', 'Microsoft JhengHei', 'Noto Sans TC', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.43
  meta:
    fontFamily: "Inter, Arial, 'PingFang TC', 'Microsoft JhengHei', 'Noto Sans TC', sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.5
  hint:
    fontFamily: "Inter, Arial, 'PingFang TC', 'Microsoft JhengHei', 'Noto Sans TC', sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.33

rounded:
  xs: 2px
  sm: 4px
  md: 5px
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
    height: 60px
  panel:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
  search-field:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    height: 40px
  primary-button:
    backgroundColor: "{colors.primary-text}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    height: 32px
  measured-green:
    backgroundColor: "{colors.primary}"
  outline-button:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    height: 32px
  login-link:
    textColor: "{colors.primary-text}"
    typography: "{typography.button}"
  category-link:
    textColor: "{colors.primary-text}"
    typography: "{typography.body}"
  filter-menu:
    backgroundColor: "{colors.control}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    height: 32px
  dropdown-search:
    backgroundColor: "{colors.control-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    height: 32px
  switch-off:
    backgroundColor: "{colors.disabled}"
    rounded: "{rounded.full}"
    height: 16px
  job-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.meta}"
    rounded: "{rounded.sm}"
  job-title:
    textColor: "{colors.primary-text}"
    typography: "{typography.job-title}"
  company-name:
    textColor: "{colors.body}"
    typography: "{typography.company}"
  job-fact:
    textColor: "{colors.sub}"
    typography: "{typography.meta}"
  job-fact-link:
    textColor: "{colors.primary-text}"
    typography: "{typography.meta}"
  skill-tag:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.sub}"
    typography: "{typography.meta}"
    rounded: "{rounded.sm}"
    height: 24px
  welcome-tag:
    backgroundColor: "{colors.tint}"
    textColor: "{colors.sub}"
    typography: "{typography.meta}"
    rounded: "{rounded.sm}"
    height: 22px
  logo-box:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.sm}"
    height: 44px
  control-outline:
    backgroundColor: "{colors.border}"
  card-divider:
    backgroundColor: "{colors.hairline}"
    height: 1px
---

# Cake-inspired design analysis

> Unofficial design analysis written from Cake's public website (cake.me). Not affiliated with, endorsed by, or provided by Cake (cake.me). No logos, company logos, job ads or brand artwork are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

Cake (formerly CakeResume) is a Taiwanese job platform popular with tech companies and startups. Compared with older job boards it is quiet and orderly:

- **One green, used for meaning.** Job titles, category links, the search outline and filled buttons are #13AB67. Nothing else is colored.
- **Small corners.** Almost everything has a 4px radius.
- **Gray menus for filters.** Six filters sit in one row as flat gray buttons with a chevron.
- **Job facts with line icons.** Openings and type, place, salary, experience and management duty, one per line.
- **Signals of attention.** Each card ends with when the employer was last active and how many people viewed it.

Use this file for job boards, SaaS directories, admin search pages and talent platforms.

## Colors

### Brand

- **Green (`{colors.primary}`, #13AB67):** titles, links, search outline, filled buttons. White on it, and it on white, is 2.9:1. That is below AA even for large text, so this file adds **`{colors.primary-text}` (#0C7A49)** at 5.3:1 for buttons, links and small text. Keep #13AB67 for icons and outlines.
- **Tint (`{colors.tint}`, #E6F3EE):** welcome tags such as `友善轉職人士`.

### Neutrals

All grays lean slightly green, which ties them to the brand color.

- **Ink (`{colors.ink}`, #0E0E0F)**, **body (`{colors.body}`, #3F3F42)** and **sub (`{colors.sub}`, #626264)**, 6.0:1 on white.
- **Page (`{colors.page}`, #F8F8F8)**, **filter fill (`{colors.control}`, #E2E6E4)**, **dropdown fill (`{colors.control-soft}`, #F0F2F1)**.
- **Borders:** `{colors.border}` (#D1D6D4) on buttons and tags, `{colors.hairline}` (#E2E6E4) between cards.

### Dark mode

Checked on 2026-12-26 at desktop width with a dark system setting: the page stays light. This file does not invent a dark palette.

## Typography

### Font Family

**Inter** (SIL OFL) for Latin and digits, then Arial, PingFang TC and Microsoft JhengHei for Chinese. Use Noto Sans TC (SIL OFL) where neither system font exists.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.page-title}` | 18px | 400 | 1.5 | Page title |
| `{typography.job-title}` | 18px | 600 | 1.5 | Job titles |
| `{typography.company}` | 14px | 600 | 1.43 | Company name, active search type |
| `{typography.button}` | 14px | 400 | 1.71 | Buttons, links |
| `{typography.body}` | 14px | 400 | 1.43 | Filters, category links, nav |
| `{typography.meta}` | 12px | 400 | 1.5 | Job facts, tags, description |
| `{typography.hint}` | 12px | 400 | 1.33 | Switch label, tooltips |

### Principles

- Two sizes do most of the work: 18px titles and 12px facts, with 14px controls between them.
- 600 is the heaviest weight and appears only on titles, company names and the active search type.
- Chinese and English mix freely in job titles; do not force a space between them if the employer did not.

### CJK Font Stacks

Follow [typography/zh-tw.md](../../typography/zh-tw.md). Set `lang="zh-Hant-TW"`.

### Line Breaking & Punctuation

- Clamp job titles to one line on desktop and three on phones.
- Clamp descriptions to two lines.
- Write salaries in short form: `4.4萬+ TWD / 月`.

## Layout

### Spacing System

4px base. 16px inside panels, 24px between the main column and the side column, 4px between filter menus.

### Grid & Container

Measured at 375px on the job search page:

- **App banner (50px)** with a green outlined button, then a 48px header with logo, language, `登入`, a filled `註冊` button and the menu.
- **Search panel:** a 335 x 40px field with a green outline, two search types with icons, category links in green, a switch for quick apply, and filter menus two across (166 x 32px).
- **Cards:** full-width white blocks with 16px padding: a 44px logo box, the title in up to three lines, company, description, tags, facts one per line, activity, then a bookmark, an outlined button and a filled button in one row.

### Desktop Layout

Measured at 1280px:

- **Container:** 1140px, from x 63 to 1203: an 849px main column, a 24px gap and a 267px side column.
- **Header (60px, white):** logo, five menus, a language menu (138 x 32px), `登入` as text and `註冊` filled.
- **Search panel (849 x 216px):** the field is 673px wide with the two search types beside it; category links and filter menus sit under it in single rows.
- **Sort row:** right aligned, a `熱門` menu and a settings icon.
- **Cards (228px tall):** logo box, title and buttons on the first row; below a hairline, description and tags on the left (about 460px) and facts on the right.
- **Side column:** a sign-up card with an icon, a sentence and two buttons.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Moderate. Panels have clear padding, and facts sit close together so a card reads as one block.

## Elevation & Depth

- Header: `0 2px 15px rgba(26, 31, 28, 0.1)`.
- Panels: `0 2px 6px rgba(26, 31, 28, 0.08)`.
- Dropdowns: `0 0 1px rgba(26, 31, 28, 0.2), 0 2px 8px rgba(26, 31, 28, 0.12)`.

## Shapes

- 4px nearly everywhere; 5px on the search panel; 2px on checkboxes.
- Full rounding only on the switch and the chat button.

## Motion & Micro-interaction

Not measured. Recommended: 150ms color changes and no movement in lists; honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Plain actions:** `快速應徵` (quick apply), `應徵`, `刊登職缺`.
- **Facts stated even when open:** `不限年資`, `不需負擔管理責任`.
- **Welcome tags:** `友善轉職人士`, `性別平等`.

## Components

### Job Card

`job-card` with `logo-box`, `job-title`, `company-name`, two-line description, `skill-tag` items, `job-fact` lines with 14px line icons, and an activity line.

### Search Panel

`search-field` with a 1px green outline and a search icon, search types, `category-link` row, switch and `filter-menu` row.

### Buttons

`primary-button` for apply and sign up, `outline-button` for secondary actions. All are 32px tall.

### Tags

`skill-tag` has an outline; `welcome-tag` has the green tint and no outline.

## Do's and Don'ts

- Do keep green for things people can click
- Do list job facts in the same order on every card
- Do use 4px corners and flat gray menus
- Don't add a second accent color
- Don't use pill shapes for tags or buttons
- Don't use Cake's logo or real company logos

## Responsive Behavior

### Breakpoints

Measured: 375px and 1280px. In-between is a recommendation: drop the side column below 1024px.

### Touch Targets

Buttons and menus are 32px tall. On touch screens give them 44px of hit area.

### Collapsing Strategy

The side column disappears, facts move under the description, filter menus go two across, and the card buttons move to the bottom of the card.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #13AB67
- Main text: `{colors.ink}` #0E0E0F
- Secondary text: `{colors.sub}` #626264
- Page or main surface: `{colors.page}` #F8F8F8
- Other roles: `{colors.primary-text}` #0C7A49, `{colors.tint}` #E6F3EE, `{colors.body}` #3F3F42, `{colors.disabled}` #D1D6D4, `{colors.control}` #E2E6E4
- Font: Inter; see Typography for the full stack and any free substitute.
- Corners: xs 2px, sm 4px, md 5px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional Taiwanese job platform: an app banner, a header with login and a filled sign-up button, a search panel with a green-outlined field, category links, a switch and gray filter menus two across, and a job card with a logo box, green title, company, two-line description, outlined tags, facts with line icons, employer activity and three buttons. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional Taiwanese job platform: an app banner, a header with login and a filled sign-up button, a search panel with a green-outlined field, category links, a switch and gray filter menus two across, and a job card with a logo box, green title, company, two-line description, outlined tags, facts with line icons, employer activity and three buttons. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Cake's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-26 from computed styles on the logged-out job search page of cake.me at 375px and 1280px viewports.
- The darker green marked as added is not from the site.

## Known Gaps

- Job detail pages, résumé editor and company pages were not measured.
