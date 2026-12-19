---
version: alpha
name: note-design-analysis
description: Japan's biggest writing and creator platform. Plain white pages, near-black ink (#08131A) used at full strength for titles and at 66 percent for details, thin 14 percent ink borders and no shadows at all. Rounded 8px buttons and fields, 20px pill chips with the selected one filled black, small cards with a wide thumbnail over a bold three-line title. Color is rare and functional, with green (#1E7B65) for paid-article prices, a pink free-trial pill (#D13E5C) and a red campaign chip (#D53C21).

colors:
  primary: "#08131A"
  ink: "#08131A"
  on-ink: "#FFFFFF"
  sub: "#5C6368"
  border: "#DCDEDF"
  border-strong: "#C9CBCD"
  canvas: "#FFFFFF"
  price: "#1E7B65"
  trial: "#D13E5C"
  campaign: "#D53C21"
  tint: "#E6F6F2"
  tag-surface: "#EAEFF2"
  tag-mark: "#545E63"
  dark:
    canvas: "#202A30"
    band: "#092520"
    on-surface: "rgba(255, 255, 255, 0.9)"
    sub: "rgba(255, 255, 255, 0.66)"
    border: "rgba(255, 255, 255, 0.12)"
    border-strong: "rgba(255, 255, 255, 0.32)"
    inverse: "#F5F8FA"
    campaign: "#B02C1E"

typography:
  section-title:
    fontFamily: "'Helvetica Neue', 'Hiragino Sans', 'Hiragino Kaku Gothic ProN', Arial, 'Noto Sans JP', Meiryo, sans-serif"
    fontSize: 20px
    fontWeight: 700
    lineHeight: 1.5
  heading:
    fontFamily: "'Helvetica Neue', 'Hiragino Sans', 'Hiragino Kaku Gothic ProN', Arial, 'Noto Sans JP', Meiryo, sans-serif"
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.5
  body:
    fontFamily: "'Helvetica Neue', 'Hiragino Sans', 'Hiragino Kaku Gothic ProN', Arial, 'Noto Sans JP', Meiryo, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
  card-title:
    fontFamily: "'Helvetica Neue', 'Hiragino Sans', 'Hiragino Kaku Gothic ProN', Arial, 'Noto Sans JP', Meiryo, sans-serif"
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.5
  meta:
    fontFamily: "'Helvetica Neue', 'Hiragino Sans', 'Hiragino Kaku Gothic ProN', Arial, 'Noto Sans JP', Meiryo, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.5
  chip:
    fontFamily: "'Helvetica Neue', 'Hiragino Sans', 'Hiragino Kaku Gothic ProN', Arial, 'Noto Sans JP', Meiryo, sans-serif"
    fontSize: 12px
    fontWeight: 700
    lineHeight: 1.5

rounded:
  xs: 4px
  sm: 6px
  md: 8px
  chip: 20px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  section: 40px
  page-margin: 16px

components:
  page:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
  button-primary:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-ink}"
    typography: "{typography.chip}"
    rounded: "{rounded.md}"
    height: 32px
  button-outline:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.chip}"
    rounded: "{rounded.md}"
    height: 32px
  search-field:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    height: 42px
  chip:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.chip}"
    rounded: "{rounded.chip}"
    height: 34px
  chip-active:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-ink}"
    typography: "{typography.chip}"
    rounded: "{rounded.chip}"
    height: 34px
  chip-campaign:
    backgroundColor: "{colors.campaign}"
    textColor: "{colors.on-ink}"
    typography: "{typography.chip}"
    rounded: "{rounded.chip}"
    height: 34px
  section-title:
    textColor: "{colors.ink}"
    typography: "{typography.section-title}"
  article-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xs}"
  article-title:
    textColor: "{colors.ink}"
    typography: "{typography.card-title}"
  article-meta:
    textColor: "{colors.sub}"
    typography: "{typography.meta}"
  price:
    textColor: "{colors.price}"
    typography: "{typography.card-title}"
  trial-pill:
    backgroundColor: "{colors.trial}"
    textColor: "{colors.on-ink}"
    typography: "{typography.chip}"
    rounded: "{rounded.full}"
  feature-band:
    backgroundColor: "{colors.tint}"
    textColor: "{colors.ink}"
  hashtag-tile:
    backgroundColor: "{colors.tag-surface}"
    textColor: "{colors.tag-mark}"
    typography: "{typography.heading}"
    rounded: "{rounded.md}"
  sidebar-campaign:
    backgroundColor: "{colors.campaign}"
    textColor: "{colors.on-ink}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
  divider:
    backgroundColor: "{colors.border}"
  outline:
    backgroundColor: "{colors.border-strong}"
  dark-page:
    backgroundColor: "{colors.dark.canvas}"
    textColor: "{colors.dark.on-surface}"
  dark-chip-active:
    backgroundColor: "{colors.dark.inverse}"
    textColor: "{colors.dark.canvas}"
    rounded: "{rounded.chip}"
---

# note-inspired design analysis

> Unofficial design analysis written from note's public website (note.com). Not affiliated with, endorsed by, or provided by note inc. No logos, illustrations, article images or brand artwork are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

note is where Japanese writers, creators and companies publish essays, newsletters and paid articles. The interface gets out of the way of the writing:

- **White and one ink.** Almost everything is white with a near-black ink (#08131A). Details use the same ink at 66% opacity, and borders use it at 14%.
- **No shadows.** Cards, fields and buttons are flat. Edges come from thin ink borders or from nothing at all.
- **Black means selected or primary.** The selected category chip and the `会員登録` (sign up) button are filled black with white text.
- **Small, functional color.** Green for paid-article prices (`¥500`), a pink `お試し無料` (free trial) pill, a red seasonal campaign chip, a pale mint band for featured sections.
- **Cards are a thumbnail and a title.** A wide image on top, a bold title clamped to three lines, then a tiny author row.

Use this file for blogs, newsletters, creator platforms, long-form reading and publishing tools.

## Colors

### Ink

- **Ink (`{colors.ink}`, also `{colors.primary}`, #08131A):** note has no brand hue in its interface; the ink is the primary color. Used for titles, body, the selected chip and primary button. 18.8:1 on white.
- **Sub (`{colors.sub}`, #5C6368):** author names, dates, counts. The site writes this as `rgba(8, 19, 26, 0.66)`; on white it renders as #5C6368, 6.1:1.
- **Border (`{colors.border}`, #DCDEDF):** the 14% ink border on fields, chips and dividers. **Border strong (`{colors.border-strong}`, #C9CBCD)** is the 22% version on a few outlined controls.

### Functional accents

- **Price green (`{colors.price}`, #1E7B65):** the price of paid articles. 5.2:1 on white.
- **Trial pink (`{colors.trial}`, #D13E5C):** the `お試し無料` pill on membership content. White text on it is 4.6:1.
- **Campaign red (`{colors.campaign}`, #D53C21):** the seasonal campaign chip and sidebar item (`note感謝祭` when measured) and its banner band. White text is 4.7:1. Treat it as a seasonal color, not a brand primary.
- **Mint tint (`{colors.tint}`, #E6F6F2):** background band for featured sections.
- **Tag surface (`{colors.tag-surface}`, #EAEFF2) with tag mark (`{colors.tag-mark}`, #545E63):** square hashtag tiles with a large `#`.

### Dark mode

note.com follows the system dark setting. The page and header turn `{colors.dark.canvas}` (#202A30, a blue-tinted charcoal), text becomes white at 90% (`{colors.dark.on-surface}`) and details white at 66% (`{colors.dark.sub}`), the same two-step opacity system as the light theme. Borders are white at 12% and 32%. The selected chip and the sign-up button invert to `{colors.dark.inverse}` (#F5F8FA) with canvas-colored text, the campaign chip darkens to `{colors.dark.campaign}` (#B02C1E), and featured bands use a deep green `{colors.dark.band}` (#092520). The paid-price green and the trial pink were not measured in dark mode.

## Typography

### Font Family

note uses system fonts: `"Helvetica Neue", "Hiragino Sans", "Hiragino Kaku Gothic ProN", Arial, "Noto Sans JP", Meiryo, sans-serif`. Latin falls through to Helvetica Neue or Arial, Japanese to Hiragino on Apple devices and Noto Sans JP or Meiryo elsewhere. Keep the same order; bundle Noto Sans JP (SIL OFL) if you need a consistent result.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.section-title}` | 20px | 700 | 1.5 | Section headings such as `今日の注目記事 ›` |
| `{typography.heading}` | 18px | 700 | 1.5 | Sub-headings, hashtag tiles |
| `{typography.body}` | 16px | 400 | 1.5 | Body, search field on phones |
| `{typography.card-title}` | 14px | 700 | 1.5 | Article titles in cards, three lines max |
| `{typography.meta}` | 12px | 400 | 1.5 | Author name, time, counts |
| `{typography.chip}` | 12px | 700 | 1.5 | Chips, header buttons, pills |

### Principles

- One line height (1.5) everywhere.
- Weight does the hierarchy work: bold for anything you click or read first, regular for everything else.
- Some section headings on phones add 1px letter spacing; body text has none.

### CJK Font Stacks

Japanese (primary market). Follow [typography/ja.md](../../typography/ja.md).

### Line Breaking & Punctuation

- Article titles clamp to three lines in cards and keep the writer's own punctuation (`【ベストバイ2026】`, `？`, `！`).
- Prices are written `¥500` with no space.

## Layout

### Spacing System

4px base. Cards sit 8px apart in horizontal rows; sections are separated by about 40px of white space.

### Grid & Container

- **Mobile (375px):** a header with the logo, search and a black 74 x 32px sign-up button; a row of 34px category chips that scrolls sideways; a 343 x 42px search field; sections of horizontally scrolling article cards, 144 x 206px each, with a 144 x 75px thumbnail.
- **Tablet and desktop:** see Desktop Layout.

### Desktop Layout

Measured at 1280px on the logged-out home page:

- **Header (65px, white):** the logo on the left, a centered 520 x 39px search field (8px radius, 1px border, 14px text), and on the right `投稿`, `ログイン` and the black `会員登録` button (74 x 32px, 8px radius).
- **Left sidebar (182px wide, starting at 16px):** a category list: `すべて` at the top, the red campaign item (16px bold white on red, 6px radius), then categories with chevrons and smaller gray sub-items.
- **Main area (from about 218px):** section headings at 20px bold followed by `›`; a row of article cards 192 x 245px, 8px apart, scrolling sideways; a row of keyword cards 250 x 248px with a two-by-two photo collage, the keyword, and a post count; then a full-width red campaign band with white cards inside.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Generous between sections, tight inside cards. Lines and color blocks are rare, so the white space alone separates content.

## Elevation & Depth

None. No element on the measured pages had a box shadow. Use borders (`{colors.border}`) or plain white space instead.

## Shapes

- 8px (`{rounded.md}`) on buttons, fields and hashtag tiles.
- 4px (`{rounded.xs}`) on article cards and thumbnails.
- 20px (`{rounded.chip}`) on category chips (34px tall, so nearly a pill).
- Full pills on the free-trial label and avatars.
- 6px on the sidebar campaign item.

## Motion & Micro-interaction

Not measured. Recommended: none beyond hover and focus states; honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Tagline style:** short and gentle: `つくる、つながる、とどける。`
- **Section names are plain:** `今日の注目記事`, `注目キーワード`, `急上昇`.
- **Counts are compact:** `3.8万件`, `8,748件`, likes as bare numbers next to a heart.
- Sample content should read like personal essays and how-to posts, not ads.

## Components

### Buttons

- **Primary (`button-primary`):** black fill, white 12px bold label, 8px radius, 32px tall.
- **Outline (`button-outline`):** white with a 1px 14% ink border.

### Category Chips

`chip` (white, 1px border), `chip-active` (black), `chip-campaign` (red). All 34px tall, 20px radius, 12px bold.

### Article Card

`article-card`: thumbnail at about 1.9:1 on top (4px radius), `article-title` (14px bold, three lines), then a 20px round avatar, the author name and relative time in `article-meta`, and a like count. Paid articles add the price in `price` green.

### Keyword Card

On desktop, a 250px card with a two-by-two image collage, the keyword in bold, a post count and a two-line description in gray.

### Free-trial Pill

`trial-pill`: pink, white 12px bold text, fully rounded.

## Do's and Don'ts

- Do keep pages white with a single ink color; use 66% ink for metadata instead of a separate gray.
- Do keep everything flat. No shadows.
- Do fill the selected chip and primary button black.
- Don't make the campaign red a brand color; it marks seasonal events only.
- Don't use note's logo, illustrations or article images.

## Responsive Behavior

### Breakpoints

Measured: 375px (single column, chips scroll sideways) and 1280px (left sidebar plus main area). In-between breakpoints are recommendations: hide the sidebar under 960px and move the categories into the chip row.

### Touch Targets

Header buttons are 32px tall and chips are 34px. On touch screens give them at least 44px of hit area.

### Collapsing Strategy

The sidebar becomes the scrolling chip row, card rows keep scrolling sideways, and the search field moves under the header.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #08131A
- Main text: `{colors.ink}` #08131A
- Secondary text: `{colors.sub}` #5C6368
- Page or main surface: `{colors.canvas}` #FFFFFF
- Other roles: `{colors.border}` #DCDEDF, `{colors.border-strong}` #C9CBCD, `{colors.price}` #1E7B65, `{colors.trial}` #D13E5C, `{colors.campaign}` #D53C21
- Font: Hiragino Sans; see Typography for the full stack and any free substitute.
- Corners: xs 4px, sm 6px, md 8px, chip 20px, full 9999px
- Dark mode (measured): `{colors.dark.canvas}` #202A30, `{colors.dark.band}` #092520, `{colors.dark.on-surface}` rgba(255, 255, 255, 0.9), `{colors.dark.sub}` rgba(255, 255, 255, 0.66), `{colors.dark.border}` rgba(255, 255, 255, 0.12), `{colors.dark.border-strong}` rgba(255, 255, 255, 0.32), `{colors.dark.inverse}` #F5F8FA, `{colors.dark.campaign}` #B02C1E

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional writing platform in Japanese: a header with login and a black sign-up button, a row of category chips with the selected one in black, a search field, a "今日の注目記事" row of three article cards (thumbnail, three-line title, author, time, likes, one paid price in green), a mint membership band with a pink "お試し無料" pill, and three hashtag tiles. Use flat colors for images. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional writing platform in Japanese: a header with login and a black sign-up button, a row of category chips with the selected one in black, a search field, a "今日の注目記事" row of three article cards (thumbnail, three-line title, author, time, likes, one paid price in green), a mint membership band with a pink "お試し無料" pill, and three hashtag tiles. Use flat colors for images. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out note's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-19 from computed styles on the logged-out note.com home page at 375px and 1280px viewports, light color scheme.
- Article pages, the editor and the creator dashboard were not measured.
- Dark mode measured on 2026-12-20 from the same home page at 375px with the browser set to a dark color scheme.

## Known Gaps

- No measurements from article reading pages, which carry most of note's typography for long text.
- The editor and paid-article purchase flow were not measured.
