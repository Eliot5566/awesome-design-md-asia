---
version: alpha
name: PayPay-design-analysis
description: Japan's most used QR-code payment app, seen through its public website. Plain white and very light gray (#F7F7F7) sections, near-black text in heavy 700 Japanese gothic, a vivid brand red (#FF0033) reserved for the brand name and small accents, and a separate bright blue (#3895FF) for every call-to-action button. Headlines are large (35px) and set in two or three short lines; key numbers are pulled out in coral red. Campaign banners sit in a two-column grid of rounded 10px tiles, and buttons are wide, tall, 6px-rounded blocks with bold labels.

colors:
  brand: "#FF0033"
  action: "#3895FF"
  on-action: "#FFFFFF"
  highlight: "#F24F4F"
  highlight-strong: "#EF3F3F"
  accent-yellow: "#FECF72"
  accent-orange: "#FEA93E"
  ink: "#242323"
  sub: "#606060"
  canvas: "#FFFFFF"
  surface: "#F7F7F7"
  surface-soft: "#F9F9F9"
  border: "#D8D8D8"
  hairline: "#E6E6E6"

typography:
  hero:
    fontFamily: "'Noto Sans JP', 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, sans-serif"
    fontSize: 31px
    fontWeight: 700
    lineHeight: 1.45
  headline:
    fontFamily: "'Noto Sans JP', 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, sans-serif"
    fontSize: 35px
    fontWeight: 700
    lineHeight: 1.6
  stat:
    fontFamily: "'Noto Sans JP', 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, sans-serif"
    fontSize: 20px
    fontWeight: 700
    lineHeight: 1.5
  button-lg:
    fontFamily: "'Noto Sans JP', 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, sans-serif"
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.6
  lead:
    fontFamily: "'Noto Sans JP', 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, sans-serif"
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.6
  title:
    fontFamily: "'Noto Sans JP', 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, sans-serif"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.5
  body:
    fontFamily: "'Noto Sans JP', 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "'Noto Sans JP', 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, sans-serif"
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.4
  note:
    fontFamily: "'Noto Sans JP', 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, sans-serif"
    fontSize: 11px
    fontWeight: 400
    lineHeight: 1.4

rounded:
  sm: 5px
  md: 6px
  lg: 10px
  xl: 20px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 40px
  section: 64px
  page-margin: 20px

components:
  button-primary:
    backgroundColor: "{colors.action}"
    textColor: "{colors.on-action}"
    typography: "{typography.button-lg}"
    rounded: "{rounded.md}"
    padding: 21px 24px
  button-secondary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.action}"
    typography: "{typography.button-lg}"
    rounded: "{rounded.md}"
    padding: 21px 24px
  button-compact:
    backgroundColor: "{colors.action}"
    textColor: "{colors.on-action}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    padding: 14px 0
  section:
    backgroundColor: "{colors.canvas}"
  section-alt:
    backgroundColor: "{colors.surface}"
  section-heading:
    textColor: "{colors.ink}"
    typography: "{typography.headline}"
  hero-title:
    textColor: "{colors.on-action}"
    typography: "{typography.hero}"
  brand-word:
    textColor: "{colors.brand}"
    typography: "{typography.title}"
  stat-line:
    textColor: "{colors.highlight}"
    typography: "{typography.stat}"
  feature-title:
    textColor: "{colors.ink}"
    typography: "{typography.stat}"
  body-text:
    textColor: "{colors.ink}"
    typography: "{typography.body}"
  lead-text:
    textColor: "{colors.ink}"
    typography: "{typography.lead}"
  footnote:
    textColor: "{colors.sub}"
    typography: "{typography.note}"
  campaign-tile:
    backgroundColor: "{colors.surface-soft}"
    rounded: "{rounded.lg}"
  icon-circle:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.full}"
  callout-box:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
  badge-new:
    backgroundColor: "{colors.highlight-strong}"
    textColor: "{colors.on-action}"
    typography: "{typography.label}"
    rounded: "{rounded.xl}"
  ribbon-yellow:
    backgroundColor: "{colors.accent-yellow}"
    textColor: "{colors.ink}"
  ribbon-orange:
    backgroundColor: "{colors.accent-orange}"
    textColor: "{colors.ink}"
---

# PayPay-inspired design analysis

> Unofficial design analysis written from PayPay's public website. Not affiliated with, endorsed by, or provided by PayPay Corporation. No logos, character art, campaign banners or other assets are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

PayPay is the QR-code wallet most people in Japan pay with; its site reports 76 million registered users. The public website explains the app to newcomers, and its style is loud, friendly and practical:

- **Red is the brand, blue is the button.** The brand red (#FF0033) appears in the brand name and small accents. Every call-to-action button is a separate bright blue (#3895FF). Do not swap them.
- **Big bold Japanese.** Section headlines are 35px weight 700 with generous 1.6 line height, broken by hand into short lines ("スマホひとつで / お支払い").
- **Numbers in coral.** Proof points ("登録ユーザー ついに7,600万人到達！") are pulled out in a softer coral red at 20px bold.
- **Campaign tiles.** Promotions are colorful rounded tiles in a two-column grid. Each tile is self-contained artwork; the page around it stays white and calm.

Use this file for payment, wallet and campaign landing pages aimed at a Japanese audience.

## Colors

### Brand & Accent

- **PayPay Red (`{colors.brand}`, #FF0033):** the brand name in text, small arrows (＞＞), brand moments. Not for buttons.
- **Action Blue (`{colors.action}`, #3895FF):** all primary buttons ("詳細を見る", "使えるお店を探す"); secondary buttons invert it as blue text and border on white.
- **Coral (`{colors.highlight}`, #F24F4F) and Coral strong (`{colors.highlight-strong}`):** statistics and "new" badges.
- **Yellow (`{colors.accent-yellow}`) and Orange (`{colors.accent-orange}`):** thin accent borders and ribbons on campaign blocks.

### Surface

- **Canvas** white and **Surface (`{colors.surface}`, #F7F7F7)** alternate by section.
- **Surface soft (`{colors.surface-soft}`)** behind campaign tiles.

### Text

- **Ink (`{colors.ink}`, #242323):** headings and body; a warm near-black.
- **Sub (`{colors.sub}`, #606060):** footnotes ("ご利用の際に…") at 11px.

### Contrast note

White on #3895FF measures about 3.0:1, which passes WCAG AA only for large or bold text. PayPay's 18px bold labels qualify; smaller white-on-blue text does not. Brand red on white is about 4.0:1, fine for bold display text, not for small body text.

## Typography

### Font Family

Noto Sans JP first (loaded as a web font), then Hiragino on Apple devices and Meiryo on Windows. All free or system fonts.

### Hierarchy

| Token | Size | Weight | Use |
| --- | --- | --- | --- |
| `{typography.headline}` | 35px | 700 | Section headlines |
| `{typography.hero}` | 31px | 700 | Hero text over photography |
| `{typography.stat}` | 20px | 700 | Statistics and feature titles |
| `{typography.button-lg}` | 18px | 700 | Large buttons |
| `{typography.lead}` | 18px | 400 | Lead paragraphs |
| `{typography.title}` | 16px | 700 | Card titles |
| `{typography.body}` | 16px | 400 | Body text |
| `{typography.label}` | 14px | 700 | Small buttons and labels |
| `{typography.note}` | 11px | 400 | Footnotes |

### Principles

- Bold is the default for anything that is not a paragraph.
- Break headlines by meaning, not by width: write each line as its own phrase and use `<br>` or `word-break: auto-phrase`.
- Footnotes are small and gray but always present next to claims ("※1").

### CJK Font Stacks

Japanese only. Set `lang="ja"` and follow [typography/ja.md](../../typography/ja.md).

### Note on Font Substitutes

All faces are free or system fonts.

## Layout

### Spacing System

Generous: 64px or more between sections, 20px page margin on phones, 24px inside buttons.

### Grid & Container

- **Hero:** full-width photo of a phone in hand with the headline overlaid in white.
- **Download row:** "いますぐPayPayアプリをダウンロード ＞＞" with store badges.
- **Campaign grid:** two columns of rounded tiles on phones.
- **Explainer sections:** a big headline, a short paragraph, an illustration or circle icons, then one blue button.

### Desktop Layout

Measured at 1280px on paypay.ne.jp:

- **Header:** 120px, white; the navigation uses 13px/700 links (はじめる, 便利に使う, PayPayポイント, 使えるお店, キャンペーン, サービス・機能一覧, よくあるご質問).
- **Hero:** a full-width photo with the H1 centered over it at 50px/700 (about 1.6 line height) in white.
- **Campaign row:** four 196px tiles in one row.
- **Content container:** 1080px. Section headings (H2) are 42px/700 in #242323, left-aligned. A highlight line such as the registered-user count is 35px/700 in #F24F4F.
- **Card grids:** two columns (512px wide, 24px gap, or 520px wide, 40px gap), three columns (300px, 32px gap) and step cards (347px, 20px gap), all with 11px corners. Card titles are 20px/700.
- **Buttons:** 250 x 58px, 6px radius, 16px/700. Filled blue (#3895FF) with white text, or white with blue text for the secondary choice, centered under their section.

See [preview/desktop.html](preview/desktop.html). The download button in the preview header is a recommendation.

### Whitespace Philosophy

Each section explains one thing and ends with one button. White space separates the steps of the story.

## Elevation & Depth

Light, functional shadows on tiles and callouts, such as `0 0 2px rgba(0,0,0,0.08), 0 1px 2px rgba(0,0,0,0.1)` and `0 4px 6px -2px rgba(0,0,0,0.08)`.

## Shapes

- 6px on buttons.
- 10px on campaign tiles and callout boxes.
- Circles for feature icons.
- 20px pills for small badges.

## Motion & Micro-interaction

Not measured. Recommended: gentle fade-ins as sections scroll into view, no autoplaying carousels when `prefers-reduced-motion` is set.

## Voice & Content Strategy

- **Tone:** cheerful, simple, polite Japanese. Benefits first: "スマホひとつでかんたんに", "登録は無料！最短1分".
- **Buttons:** short destinations: "詳細を見る", "使えるお店を探す", "PayPayの始め方".
- **Footnotes:** every claim gets a "※" note in small gray text.
- **Money:** yen with commas; points as "ポイント".

## Components

### Buttons

- **Primary (`button-primary`):** full-width blue block, 6px radius, white 18px bold label, about 70px tall.
- **Secondary (`button-secondary`):** white with blue border and blue label, same size.
- **Compact (`button-compact`):** smaller blue button inside cards, 14px bold.

### Campaign Tile

`campaign-tile`: rounded 10px tile with its own illustration and copy, two per row on phones.

### Stat Line

`stat-line`: coral 20px bold sentence with a footnote marker, above a feature list.

### Feature Block

Circle icon, `feature-title`, one or two lines of body text.

## Do's and Don'ts

- Do use blue for every button and red only for the brand.
- Do keep each section to one message and one button.
- Do add footnotes next to numbers and claims.
- Don't use PayPay's logo, red speech-bubble mark or character art.
- Don't put small white text on the blue.

## Responsive Behavior

### Breakpoints

Measured at 375px. Wider screens center the same single column and widen the campaign grid.

### Touch Targets

Buttons are 50 to 70px tall. Keep that size.

### Collapsing Strategy

Navigation collapses into a hamburger menu in the header.

## Agent Prompt Guide

### Quick Reference

- Main text: `{colors.ink}` #242323
- Secondary text: `{colors.sub}` #606060
- Page or main surface: `{colors.canvas}` #FFFFFF
- Other roles: `{colors.brand}` #FF0033, `{colors.action}` #3895FF, `{colors.highlight}` #F24F4F, `{colors.highlight-strong}` #EF3F3F, `{colors.accent-yellow}` #FECF72
- Font: Noto Sans JP; see Typography for the full stack and any free substitute.
- Corners: sm 5px, md 6px, lg 10px, xl 20px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML landing page for a fictional QR payment app: a hero headline, a download line, two campaign tiles, a statistic with a footnote, and a section with one primary and one secondary button. Follow DESIGN.md."
- Desktop page: "Build a single mobile HTML landing page for a fictional QR payment app: a hero headline, a download line, two campaign tiles, a statistic with a footnote, and a section with one primary and one secondary button. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out PayPay's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-16 from paypay.ne.jp (top page) in a 375px mobile viewport, from computed styles. Non-essential cookies were declined.
- The PayPay app was not measured.
- Desktop layout measured on 2026-12-18 from paypay.ne.jp at a 1280px viewport.

## Known Gaps

- No in-app screens (payment, scan, balance). The components describe the public site.
- Motion was not measured.
