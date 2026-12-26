---
version: alpha
name: Pantip-design-analysis
description: Thailand's biggest discussion forum, purple and dark by default. Layered violet surfaces from #1F1D33 to #44416F, pale lavender text at three strengths, gold (#FBC02D) for section titles, and corner ribbons on pinned topics, with a fixed side menu on desktop.

colors:
  primary: "#7459C8"
  primary-outline: "#9575CD"
  on-primary: "#FFFFFF"
  link: "#B39DDB"
  gold: "#FBC02D"
  page: "#3C3963"
  surface: "#353156"
  bar: "#2D2A49"
  head: "#1F1D33"
  chip: "#44416F"
  outline: "#7976A0"
  ink: "#D2CEE1"
  sub: "#A19DB6"
  faint: "#6B6786"
  label: "#9D9AC0"
  snackbar: "#212121"
  light-button: "#E9E5F6"

typography:
  section-title:
    fontFamily: "Roboto, 'Noto Sans Thai', 'IBM Plex Sans Thai', 'Helvetica Neue', Helvetica, Arial, sans-serif"
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.5
  topic-strong:
    fontFamily: "Roboto, 'Noto Sans Thai', 'IBM Plex Sans Thai', 'Helvetica Neue', Helvetica, Arial, sans-serif"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.5
  topic:
    fontFamily: "Roboto, 'Noto Sans Thai', 'IBM Plex Sans Thai', 'Helvetica Neue', Helvetica, Arial, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
  crumb:
    fontFamily: "Roboto, 'Noto Sans Thai', 'IBM Plex Sans Thai', 'Helvetica Neue', Helvetica, Arial, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.75
  body:
    fontFamily: "Roboto, 'Noto Sans Thai', 'IBM Plex Sans Thai', 'Helvetica Neue', Helvetica, Arial, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
  button:
    fontFamily: "Roboto, 'Noto Sans Thai', 'IBM Plex Sans Thai', 'Helvetica Neue', Helvetica, Arial, sans-serif"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.86
  link-strong:
    fontFamily: "Roboto, 'Noto Sans Thai', 'IBM Plex Sans Thai', 'Helvetica Neue', Helvetica, Arial, sans-serif"
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.5
  author:
    fontFamily: "Roboto, 'Noto Sans Thai', 'IBM Plex Sans Thai', 'Helvetica Neue', Helvetica, Arial, sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.5
  meta:
    fontFamily: "Roboto, 'Noto Sans Thai', 'IBM Plex Sans Thai', 'Helvetica Neue', Helvetica, Arial, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.5

rounded:
  xs: 2px
  sm: 4px
  chip: 18px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 16px
  lg: 20px
  xl: 30px
  page-margin: 16px

components:
  page:
    backgroundColor: "{colors.page}"
    textColor: "{colors.ink}"
  top-bar:
    backgroundColor: "{colors.bar}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    height: 50px
  bottom-bar:
    backgroundColor: "{colors.bar}"
    textColor: "{colors.ink}"
  search-field:
    backgroundColor: "{colors.chip}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.xs}"
    height: 30px
  side-menu:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.crumb}"
  side-menu-active:
    backgroundColor: "{colors.bar}"
    textColor: "{colors.ink}"
    typography: "{typography.crumb}"
  nav-chip:
    backgroundColor: "{colors.chip}"
    textColor: "{colors.sub}"
    typography: "{typography.body}"
    rounded: "{rounded.chip}"
    height: 36px
  nav-chip-active:
    backgroundColor: "{colors.chip}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.chip}"
    height: 36px
  chip-ring:
    backgroundColor: "{colors.primary-outline}"
  path-bar:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.sub}"
    typography: "{typography.crumb}"
    height: 43px
  panel:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.topic}"
    rounded: "{rounded.sm}"
  panel-head:
    backgroundColor: "{colors.head}"
    textColor: "{colors.gold}"
    typography: "{typography.section-title}"
    height: 49px
  panel-outline:
    backgroundColor: "{colors.outline}"
  topic-row:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.topic}"
  topic-highlight:
    textColor: "{colors.gold}"
    typography: "{typography.topic-strong}"
  room-label:
    textColor: "{colors.ink}"
    typography: "{typography.meta}"
  pick-card:
    backgroundColor: "{colors.page}"
    textColor: "{colors.ink}"
    typography: "{typography.topic}"
    rounded: "{rounded.sm}"
  author:
    textColor: "{colors.label}"
    typography: "{typography.author}"
  meta:
    textColor: "{colors.sub}"
    typography: "{typography.meta}"
  measured-faint:
    textColor: "{colors.faint}"
    typography: "{typography.meta}"
  primary-button:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.xs}"
    height: 36px
  notice:
    backgroundColor: "{colors.snackbar}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
  notice-link:
    backgroundColor: "{colors.snackbar}"
    textColor: "{colors.link}"
    typography: "{typography.link-strong}"
  arrow-button:
    backgroundColor: "{colors.light-button}"
    textColor: "{colors.head}"
    rounded: "{rounded.full}"
    height: 36px
---

# Pantip-inspired design analysis

> Unofficial design analysis written from Pantip's public website (pantip.com). Not affiliated with, endorsed by, or provided by Internet Marketing Co., Ltd.. No logos, characters, room icons, banners, topics or brand artwork are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

Pantip is Thailand's largest discussion forum, organized in rooms (ห้อง) such as cooking, travel and electronics. Its purple has been part of Thai internet life for decades:

- **Dark by default.** With a light system setting the page is still deep violet. The surfaces are layers of one hue, never gray or black.
- **Lavender text at three strengths.** One color, #E9E5F6, at 87%, 60% and 30%.
- **Gold for section titles.** #FBC02D marks headings, highlighted words and the shop link.
- **Ribbons in the corner.** Pinned topics carry a diagonal orange or green ribbon.
- **Topics are the content.** Lists show the title, writer, date and comment count; pictures are optional.

Use this file for forums, communities, chat and gaming products, and dark interfaces that should not be gray.

## Colors

### Surfaces

From darkest to lightest, all violet:

- **Head (`{colors.head}`, #1F1D33):** panel headings and 1px lines between bars.
- **Bar (`{colors.bar}`, #2D2A49):** top bar, bottom bar, active menu item.
- **Surface (`{colors.surface}`, #353156):** panels, side menu, path bar.
- **Page (`{colors.page}`, #3C3963):** the page itself, and cards that sit inside a panel.
- **Chip (`{colors.chip}`, #44416F):** navigation chips and the search field.
- **Outline (`{colors.outline}`, #7976A0):** the 1px line around panels.

### Text

The site uses #E9E5F6 with opacity. The solid values below are the result on `{colors.surface}`:

- **Ink (`{colors.ink}`, #D2CEE1):** 87%, 7.9:1.
- **Sub (`{colors.sub}`, #A19DB6):** 60%, 4.6:1.
- **Faint (`{colors.faint}`, #6B6786):** 30%, 2.2:1. The site uses it for dates and comment icons; use `sub` for anything people should read.
- **Author (`{colors.label}`, #9D9AC0):** 4.5:1.

### Accents

- **Gold (`{colors.gold}`, #FBC02D):** 9.8:1 on a panel heading.
- **Purple (`{colors.primary}`, #7459C8):** filled buttons, 5.2:1 with white, with a 1px #9575CD outline. The same #9575CD is the 3px ring around the active chip.
- **Link (`{colors.link}`, #B39DDB):** links inside notices.

### Dark mode

The site is dark in both settings: these values were measured on 2026-12-26 with a light system setting. No light theme was offered to a logged-out visitor, so none is described.

## Typography

### Font Family

**Roboto** for Latin. Roboto has no Thai letters, so Thai falls through to the system font. Name **Noto Sans Thai** (SIL OFL) after Roboto for a steady result.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.section-title}` | 16px | 500 | 1.5 | Section titles in gold |
| `{typography.topic-strong}` | 16px | 700 | 1.5 | Highlighted words in a pinned topic |
| `{typography.topic}` | 16px | 400 | 1.5 | Topic titles |
| `{typography.crumb}` | 14px | 500 | 1.75 | Page path, menu labels |
| `{typography.body}` | 14px | 400 | 1.5 | Chips, search, header links |
| `{typography.button}` | 14px | 600 | 1.86 | Filled button |
| `{typography.link-strong}` | 14px | 700 | 1.5 | Link inside a notice |
| `{typography.author}` | 12px | 500 | 1.5 | Author name |
| `{typography.meta}` | 12px | 400 | 1.5 | Dates, counts, room names |

### Principles

- 16px for topic titles, 14px for the interface, 12px for details. There is nothing larger on the page.
- Titles are regular weight. Bold gold marks the few words that matter in a pinned topic.
- On dark violet, avoid thin weights for Thai: strokes close up.

### CJK Font Stacks

Not applicable; Pantip is in Thai. Follow [typography/th.md](../../typography/th.md), which covers line breaking without spaces between words.

### Line Breaking & Punctuation

- Keep a line height of 1.5 so vowels and tone marks do not touch the line above.
- Topic titles can be long and often contain slashes between questions; let them wrap to three lines on phones.
- Shorten dates in Thai: `25 ธ.ค.`

## Layout

### Spacing System

4 and 8px base. 16px inside panels, 30px page margins on desktop, 20px between panels.

### Grid & Container

Measured at 375px on the home page:

- **Top bar (50px):** menu, search, shop and account icons.
- **Chips:** a sideways row of 36px chips with icons; the active one has a 3px lavender ring.
- **Path bar (43px)** with the page name, then full-width panels.
- **Panel:** a 49px heading in gold on the darkest violet, then rows with 16px titles, indented 60px to leave room for the ribbon.
- **Rooms:** a grid of 100px cells with a line icon and a 12px label.
- **Bottom bar (56px):** five icons, no labels.

### Desktop Layout

Measured at 1280px:

- **Side menu (240px, fixed):** icon and label rows 40px tall, the active one on a darker violet, then small gray links and social icons at the bottom.
- **Top bar (50px):** menu, logo, a 542 x 30px search field, then `ตั้งกระทู้` (new topic), community, shop and login.
- **Content:** 965px, from x 270 to 1235. Panels have a 1px #7976A0 outline and 4px corners.
- **Rooms:** one row of 100px cells with round arrow buttons at both ends.
- **Picks:** cards 201 x 216px in a slider with large arrows.
- **Lower part:** a wide topic list with a narrower column for popular tags, whose heading has a 3px yellow line on top.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Compact lists with steady 16px padding. The violet layers do the separating, so few lines are needed.

## Elevation & Depth

- Bars: `0 3px 8px rgba(0, 0, 0, 0.2)`.
- Panels and cards: `0 2px 2px rgba(0, 0, 0, 0.16)`.
- Lighter violet means closer to the reader, except panel headings, which are the darkest.

## Shapes

- 4px on panels and cards, 2px on buttons and the search field.
- 18px on chips; circles for arrow buttons.
- Ribbons run at 45 degrees across the top left corner of a row.

## Motion & Micro-interaction

Not measured. Recommended: 150ms color changes and no movement in lists; honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **The community writes the headlines.** Titles are questions and stories in everyday Thai.
- **Room names are playful:** the cooking room is `ก้นครัว` (back of the kitchen).
- **Labels are short,** mixing Thai and English: `My Feed`, `ตั้งกระทู้`.

## Components

### Panel

`panel` with a `panel-outline`, a `panel-head` in gold, and `topic-row` items divided by a line of lavender at 8%.

### Topic Row

Optional ribbon, `topic` title, then `author`, `meta` date and a comment count with an icon.

### Nav Chip

`nav-chip` with an icon and label; `nav-chip-active` adds a 3px inner `chip-ring`.

### Side Menu

`side-menu` with 24px icons and labels; `side-menu-active` is a darker row.

### Room Grid

A line icon in lavender with a `room-label`, 100px square.

## Do's and Don'ts

- Do build depth from one violet hue
- Do use gold only for headings and highlighted words
- Do keep topic titles at 16px regular
- Don't use neutral gray or pure black surfaces
- Don't set body text in pure white
- Don't use Pantip's logo, characters or real topics

## Responsive Behavior

### Breakpoints

Measured: 375px and 1280px. In-between is a recommendation: hide the side menu below 1024px.

### Touch Targets

Chips are 36px tall and room cells 100px. Give chips 44px of hit area.

### Collapsing Strategy

The side menu moves behind the menu icon and into chips; the bottom bar appears; panels lose their side margins and corners.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #7459C8
- Main text: `{colors.ink}` #D2CEE1
- Secondary text: `{colors.sub}` #A19DB6
- Page or main surface: `{colors.page}` #3C3963
- Other roles: `{colors.primary-outline}` #9575CD, `{colors.link}` #B39DDB, `{colors.gold}` #FBC02D, `{colors.surface}` #353156, `{colors.bar}` #2D2A49
- Font: Noto Sans Thai; see Typography for the full stack and any free substitute.
- Corners: xs 2px, sm 4px, chip 18px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional Thai discussion forum, dark violet by default: a top bar, navigation chips with a lavender ring on the active one, a path bar, an announcements panel with gold heading and corner ribbons, a room grid with line icons, a list of topics with writer, date and comment count, and a bottom icon bar. Invent every topic. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional Thai discussion forum, dark violet by default: a top bar, navigation chips with a lavender ring on the active one, a path bar, an announcements panel with gold heading and corner ribbons, a room grid with line icons, a list of topics with writer, date and comment count, and a bottom icon bar. Invent every topic. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > Line Breaking & Punctuation" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Pantip's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-26 from computed styles on the logged-out pantip.com home page at 375px and 1280px viewports with a light system setting. A cookie notice was open and left unanswered.
- Solid text colors are calculated from the measured opacities on #353156.

## Known Gaps

- Topic pages, comments and the editor were not measured.
- Ribbons and room icons are images, so their colors are not listed.
