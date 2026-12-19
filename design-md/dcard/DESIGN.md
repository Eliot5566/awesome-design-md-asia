---
version: alpha
name: Dcard-design-analysis
description: Taiwan's largest anonymous community, built for students and young adults. A light gray page (#F2F2F2) with full-width white post blocks, text in translucent black at three opacities, and one calm sky blue (#3397CF) for the active tab, links, the floating compose button and the bottom-bar selection. Posts read top to bottom as board, author line, bold-ish title, one-line excerpt, an optional row of rounded photos, then reaction and comment counts. Type is Roboto for Latin with PingFang TC or Microsoft JhengHei for Chinese, almost all at weight 500. Corners are 8px on images and circles on avatars; the only shadow is a soft blue glow under the compose button.

colors:
  primary: "#3397CF"
  primary-hover: "#5AB0DB"
  secondary: "#006AA6"
  tertiary: "#00324E"
  primary-hint: "#E7F3F9"
  on-primary: "#FFFFFF"
  premium: "#FFC51B"
  text-primary: "rgba(0, 0, 0, 0.85)"
  text-secondary: "rgba(0, 0, 0, 0.5)"
  text-hint: "rgba(0, 0, 0, 0.35)"
  text-disabled: "rgba(0, 0, 0, 0.2)"
  canvas: "#FFFFFF"
  page: "#F2F2F2"
  container: "rgba(0, 0, 0, 0.05)"
  border: "#CACACA"
  separator: "rgba(0, 0, 0, 0.1)"
  button-disabled: "#E0E0E0"
  danger: "#EA5C5C"
  danger-hint: "#FFEFEC"
  reminder: "#F0A955"
  success: "#49BD69"
  snackbar: "#2C2C2C"
  overlay: "rgba(0, 0, 0, 0.4)"
  topic: "#BF8FF0"
  identity-female: "#CB3A6B"
  identity-male: "#1C7FAC"
  identity-other: "#2C2C2C"

typography:
  headline:
    fontFamily: "Roboto, 'Helvetica Neue', Helvetica, Arial, 'PingFang TC', 'Heiti TC', 'Microsoft JhengHei', 'Noto Sans TC', sans-serif"
    fontSize: 20px
    fontWeight: 500
    lineHeight: 1.4
  post-title:
    fontFamily: "Roboto, 'Helvetica Neue', Helvetica, Arial, 'PingFang TC', 'Heiti TC', 'Microsoft JhengHei', 'Noto Sans TC', sans-serif"
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.375
  body:
    fontFamily: "Roboto, 'Helvetica Neue', Helvetica, Arial, 'PingFang TC', 'Heiti TC', 'Microsoft JhengHei', 'Noto Sans TC', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.43
  label:
    fontFamily: "Roboto, 'Helvetica Neue', Helvetica, Arial, 'PingFang TC', 'Heiti TC', 'Microsoft JhengHei', 'Noto Sans TC', sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.43
  meta:
    fontFamily: "Roboto, 'Helvetica Neue', Helvetica, Arial, 'PingFang TC', 'Heiti TC', 'Microsoft JhengHei', 'Noto Sans TC', sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.42
  article:
    fontFamily: "Roboto, 'Helvetica Neue', Helvetica, Arial, 'PingFang TC', 'Heiti TC', 'Microsoft JhengHei', 'Noto Sans TC', sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.75

rounded:
  sm: 4px
  md: 8px
  lg: 10px
  xl: 16px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  post-gap: 8px
  page-margin: 16px
  avatar: 32px

components:
  page:
    backgroundColor: "{colors.page}"
  top-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.text-primary}"
    height: 56px
  tab:
    textColor: "{colors.text-secondary}"
    typography: "{typography.label}"
    height: 44px
  tab-active:
    textColor: "{colors.text-primary}"
    typography: "{typography.label}"
  filter-bar:
    backgroundColor: "{colors.page}"
    textColor: "{colors.text-primary}"
    typography: "{typography.label}"
    height: 48px
  post-block:
    backgroundColor: "{colors.canvas}"
    padding: 16px
  board-name:
    textColor: "{colors.text-primary}"
    typography: "{typography.label}"
  author-line:
    textColor: "{colors.text-secondary}"
    typography: "{typography.meta}"
  post-title:
    textColor: "{colors.text-primary}"
    typography: "{typography.post-title}"
  post-excerpt:
    textColor: "{colors.text-secondary}"
    typography: "{typography.body}"
  post-image:
    rounded: "{rounded.md}"
  reaction-count:
    textColor: "{colors.text-secondary}"
    typography: "{typography.label}"
  avatar:
    rounded: "{rounded.full}"
    size: 32px
  fab-compose:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.full}"
    size: 48px
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label}"
    rounded: "{rounded.lg}"
    height: 36px
  button-primary-hover:
    backgroundColor: "{colors.primary-hover}"
  button-disabled:
    backgroundColor: "{colors.button-disabled}"
    textColor: "{colors.text-disabled}"
  link:
    textColor: "{colors.secondary}"
  hint-banner:
    backgroundColor: "{colors.primary-hint}"
    textColor: "{colors.tertiary}"
    rounded: "{rounded.md}"
  bottom-tab-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.text-hint}"
  bottom-tab-active:
    textColor: "{colors.primary}"
  snackbar:
    backgroundColor: "{colors.snackbar}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
  overlay:
    backgroundColor: "{colors.overlay}"
  premium-badge:
    backgroundColor: "{colors.premium}"
    textColor: "{colors.text-primary}"
    typography: "{typography.meta}"
    rounded: "{rounded.sm}"
  error-banner:
    backgroundColor: "{colors.danger-hint}"
    textColor: "{colors.danger}"
  article-body:
    textColor: "{colors.text-primary}"
    typography: "{typography.article}"
  page-heading:
    textColor: "{colors.text-primary}"
    typography: "{typography.headline}"
---

# Dcard-inspired design analysis

> Unofficial design analysis written from Dcard's public website. Not affiliated with, endorsed by, or provided by Dcard Taiwan Ltd. No logos, illustrations, member content or other assets are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

Dcard is where Taiwanese students and young adults talk anonymously by board (女孩板, 感情板, 有趣板, school boards). The interface is a reading app first:

- **Feed of posts, not cards.** Each post is a full-width white block on a light gray page, separated by an 8px gray gap. No card borders, no shadows, no rounded block corners.
- **Grayscale by opacity.** Text is black at 85%, 50% and 35% opacity rather than fixed grays, so the hierarchy holds on any white surface.
- **One blue, used sparingly.** Sky blue (#3397CF) marks where you are (active tab underline, selected bottom tab) and what you can do next (compose button, open-in-app button). Titles and counts stay black.
- **Medium weight everywhere.** Almost all UI text is weight 500, including excerpts and metadata, which gives Chinese text a slightly firmer, friendlier color than regular weight.
- **Identity as small markers.** The author line shows a school name or "匿名" with the time ("國立屏東大學 · 1 天"); a small badge on the avatar carries the identity color.

Use this file for community feeds, forums, comment threads and content apps for a Taiwanese audience.

## Colors

### Brand & Accent

- **Dcard Blue (`{colors.primary}`, #3397CF):** active states, compose button, primary buttons. Hover lightens to `{colors.primary-hover}`.
- **Secondary blue (`{colors.secondary}`, #006AA6):** links and blue text; it has enough contrast for body-size text where the primary does not.
- **Deep navy (`{colors.tertiary}`, #00324E):** text on the light blue `{colors.primary-hint}` banner.
- **Premium yellow (`{colors.premium}`, #FFC51B):** paid membership badges only.

### Surface

- **Page (`{colors.page}`, #F2F2F2):** the background behind the feed and the filter bar.
- **Canvas (`{colors.canvas}`):** post blocks, top bar, bottom bar.
- **Container (`{colors.container}`, black at 5%):** chips and grouped controls on white.

### Text

- **Primary (`{colors.text-primary}`, black 85%):** board names, titles, counts.
- **Secondary (`{colors.text-secondary}`, black 50%):** excerpts, author line, inactive tabs.
- **Hint (`{colors.text-hint}`, black 35%):** placeholders, inactive bottom-bar icons.
- **Disabled (`{colors.text-disabled}`, black 20%).**

### Hairlines & Borders

- **Separator (`{colors.separator}`, black 10%)** inside blocks; **Border (`{colors.border}`, #CACACA)** around inputs and outlined buttons.

### Semantic

- **Danger (`{colors.danger}`, #EA5C5C)** with `{colors.danger-hint}`, **Reminder (`{colors.reminder}`, #F0A955)**, **Success (`{colors.success}`, #49BD69)**.
- **Snackbar (`{colors.snackbar}`, #2C2C2C)** with white text for toasts.

### Identity colors

The stylesheet defines `{colors.identity-female}` (#CB3A6B), `{colors.identity-male}` (#1C7FAC) and `{colors.identity-other}` (#2C2C2C), with lighter variants, for member identity markers. Use them only for small markers next to an avatar, never for text or buttons.

### Contrast note

White on #3397CF measures about 3.3:1: fine for the compose icon and 14px/500 button labels at a stretch, not for small text. Use `{colors.secondary}` (#006AA6, 5.8:1 on white) for blue text.

## Typography

### Font Family

Roboto first for Latin letters and digits, then the platform Traditional Chinese face: PingFang TC on Apple devices, Heiti TC on older macOS, Microsoft JhengHei on Windows. Noto Sans TC is added here as the open fallback for Android and Linux.

### Hierarchy

| Token | Size | Weight | Use |
| --- | --- | --- | --- |
| `{typography.headline}` | 20px | 500 | Board and page headings |
| `{typography.post-title}` | 16px | 500 | Post titles in the feed |
| `{typography.article}` | 16px | 400 | Post body on the article page (recommended line height 1.75) |
| `{typography.label}` | 14px | 500 | Board names, tabs, counts, buttons |
| `{typography.body}` | 14px | 400 | Excerpts |
| `{typography.meta}` | 12px | 500 | Author line, timestamps |

### Principles

- Weight 500 is the default for UI text. Do not go to 700; Dcard titles are distinguished by size and color, not heavy weight.
- Titles and excerpts are each clamped to one line in the feed with an ellipsis.
- Emoji appear inline in titles (members use them a lot); make sure the stack ends with an emoji-capable fallback.

### CJK Font Stacks

Traditional Chinese is the only UI language. Set `lang="zh-Hant-TW"` and follow [typography/zh-tw.md](../../typography/zh-tw.md). Dcard's Latin-first stack means digits in counts ("1426", "52") render in Roboto, which keeps them compact.

### Line Breaking & Punctuation

- Member-written titles mix Chinese, Latin, digits and emoji with whatever spacing the author used. Do not normalize spacing in user content.
- Full-width punctuation in Chinese text; the author line uses a middle dot with spaces ("國立屏東大學 · 1 天").

### Note on Font Substitutes

All faces are system or free fonts. No substitution needed.

## Layout

### Spacing System

4px base; 16px page margin and post padding; 8px gaps between posts and between images in a photo row.

### Grid & Container

- **Mobile feed:** single column. Top bar (logo, notifications), a two-tab switcher (全部 / 追蹤) with a blue underline under the active tab, a gray filter bar (熱門 ▾ and a settings icon), then posts.
- **Post block:** avatar (a circle, about 32px) and board name on the first line, author and time under it, title, excerpt, optional horizontal row of square-ish photos with 8px corners, then the reaction row.

### Desktop Layout

Not measured: dcard.tw showed a bot check at a desktop viewport, and it was not bypassed. The layout below is a recommendation built from the measured tokens:

- A 48px header in the darker blue (`{colors.secondary}`, #006AA6) with the wordmark, a centered search field and icons on the right.
- A 1000px centered layout in three columns: a 200px board list on the left (the current board in blue on white), the 600px feed of white post blocks in the middle, and a narrow column for trending topics on the right, all on the gray page (`{colors.page}`).
- Posts keep the mobile structure: board and author line, 18px bold title, one-line excerpt, optional photo row with 8px corners, and the reaction row.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Comfortable but not airy: one 16px margin everywhere, and the gray 8px gap does the separating instead of extra white space.

## Elevation & Depth

Flat. The only notable shadow is under the floating compose button: `0 3px 12px #3397CF`, a blue glow rather than a gray shadow. Modals sit on a 40% black overlay.

## Shapes

- 8px on photos and most controls.
- 10px on the small floating "App 內打開" button (36px tall).
- Circles for avatars and the compose button.
- Post blocks are square-cornered and full width.

## Motion & Micro-interaction

Not measured. Recommended: keep feedback quick and small (tab underline moves, a reaction pops once when tapped) and honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Tone:** casual Taiwanese Mandarin, the way students talk. Short labels: `熱門`, `追蹤`, `App 內打開`.
- **Terminology:** boards are 板 (`女孩板`), posts are 文章, the anonymous author is `匿名`, schools appear by full name.
- **Time:** relative and short: `23 小時`, `1 天`.
- **Counts:** plain integers next to icons, no "K" abbreviations at small sizes.

## Components

### Top Bar and Tabs

White top bar with the wordmark on the left and a bell on the right. Below it, two equal tabs; the active tab label is primary text with a `{colors.primary}` underline spanning the tab.

### Filter Bar

Gray (`{colors.page}`) 48px strip with the sort selector ("熱門 ▾") on the left and a settings gear on the right.

### Post Block

`post-block` with `board-name`, `author-line`, `post-title`, `post-excerpt`, optional `post-image` row, and a reaction row: stacked reaction emoji with a total count, a comment icon with count, a bookmark icon with count and a share icon with count, all in `{typography.label}` at 50% black.

### Compose Button

`fab-compose`: 48px blue circle with a white pencil icon, bottom-right above the tab bar, with the blue glow shadow.

### Bottom Tab Bar

Four icons without labels (home, boards, search, profile). Inactive icons are 35% black; the active icon is blue.

### Buttons

- **Primary (`button-primary`):** blue fill, white 14px/500 label, 10px radius, 36px tall.
- **Disabled (`button-disabled`):** `#E0E0E0` with 20% black text.

### Snackbar and Banners

Dark `snackbar` for confirmations; `hint-banner` (light blue with navy text) for tips; `error-banner` for errors.

## Do's and Don'ts

- Do keep posts as full-width white blocks on the gray page.
- Do express text hierarchy with black at 85%, 50% and 35%.
- Do keep blue for location and the next action.
- Don't add shadows or rounded corners to post blocks.
- Don't bold titles to 700.
- Don't use identity colors for anything larger than a small marker.
- Don't reproduce real member posts in samples; write your own.

## Responsive Behavior

### Breakpoints

Phones get the single-column feed with a bottom tab bar. The desktop layout was not measured; see Desktop Layout for a recommended version.

### Touch Targets

Tabs are 44px tall, the compose button 48px. Keep reaction icons padded to at least 40px tap areas.

### Collapsing Strategy

On phones, board browsing and search are their own tabs in the bottom bar.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #3397CF
- Secondary text: `{colors.secondary}` #006AA6
- Page or main surface: `{colors.page}` #F2F2F2
- Other roles: `{colors.primary-hover}` #5AB0DB, `{colors.tertiary}` #00324E, `{colors.primary-hint}` #E7F3F9, `{colors.premium}` #FFC51B, `{colors.text-primary}` rgba(0, 0, 0, 0.85)
- Font: PingFang TC; see Typography for the full stack and any free substitute.
- Corners: sm 4px, md 8px, lg 10px, xl 16px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional campus community app. Show the hot feed with two posts from different boards: board name, school or anonymous author, time, title, one-line excerpt, an optional row of photos and reaction counts. Use emoji for photos. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional campus community app. Show the hot feed with two posts from different boards: board name, school or anonymous author, time, title, one-line excerpt, an optional row of photos and reaction counts. Use emoji for photos. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Dcard's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-16 from dcard.tw (`/f`, the public feed) in a 375px mobile viewport: computed styles, and the CSS custom properties the site serves (for example `--color-dcard-primary`).
- No Dcard brand guideline was used.

## Known Gaps

- How the identity colors map to specific markers was not verified; treat the guidance above as conservative.
- The desktop layout, article pages, comment threads and the private messaging feature were not measured. `{typography.article}` line height is a recommendation.
- Dark mode was not measured.
