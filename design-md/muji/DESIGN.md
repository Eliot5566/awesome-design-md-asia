---
version: alpha
name: MUJI-design-analysis
description: Japan's "no-brand" lifestyle store, translated to the screen. Unbleached-cotton beige (#F2F1ED) bands and white panels, cool dark-gray text (#3C3C43) at medium weight, and a deep burgundy (#7F0019) used so rarely that it reads as a signature rather than a color. There are no rounded corners and no shadows anywhere; separation comes from beige versus white, thin gray rules and space. Product and feature photography is natural and softly lit, laid out in a calm two-column grid with short captions under each image.

colors:
  brand: "#7F0019"
  sale: "#DC063A"
  alert: "#C80915"
  on-brand: "#FFFFFF"
  ink: "#1D1D1F"
  body: "#3C3C43"
  sub: "#6D6D72"
  muted: "#9D9DA0"
  disabled: "#C4C4C6"
  rule: "#D8D8D9"
  hairline: "#EBEBEC"
  surface: "#F5F5F5"
  canvas: "#FFFFFF"
  kinari: "#F4EEDE"
  beige-100: "#F2F1ED"
  beige-300: "#E8DABF"
  beige-400: "#E0CEAA"

typography:
  headline:
    fontFamily: "'Helvetica Neue', Helvetica, 'Noto Sans JP', 'Hiragino Sans', 'Noto Sans TC', sans-serif"
    fontSize: 22px
    fontWeight: 700
    lineHeight: 1.6
  body-lg:
    fontFamily: "'Helvetica Neue', Helvetica, 'Noto Sans JP', 'Hiragino Sans', 'Noto Sans TC', sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.6
  title:
    fontFamily: "'Helvetica Neue', Helvetica, 'Noto Sans JP', 'Hiragino Sans', 'Noto Sans TC', sans-serif"
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.6
  body:
    fontFamily: "'Helvetica Neue', Helvetica, 'Noto Sans JP', 'Hiragino Sans', 'Noto Sans TC', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "'Helvetica Neue', Helvetica, 'Noto Sans JP', 'Hiragino Sans', 'Noto Sans TC', sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.6
  caption:
    fontFamily: "'Helvetica Neue', Helvetica, 'Noto Sans JP', 'Hiragino Sans', 'Noto Sans TC', sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.6

rounded:
  none: 0px

spacing:
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 40px
  page-margin: 12px
  grid-gap: 12px

components:
  page:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
  band:
    backgroundColor: "{colors.beige-100}"
  section-heading:
    textColor: "{colors.ink}"
    typography: "{typography.headline}"
  feature-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
  feature-image:
    rounded: "{rounded.none}"
  notice-box:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.body}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
  link:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
  header:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
  button-primary:
    backgroundColor: "{colors.brand}"
    textColor: "{colors.on-brand}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    height: 48px
  button-secondary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    height: 48px
  price:
    textColor: "{colors.ink}"
    typography: "{typography.title}"
  price-sale:
    textColor: "{colors.sale}"
    typography: "{typography.title}"
  error-text:
    textColor: "{colors.alert}"
    typography: "{typography.body}"
  meta-text:
    textColor: "{colors.sub}"
    typography: "{typography.caption}"
  placeholder-text:
    textColor: "{colors.muted}"
  disabled-text:
    textColor: "{colors.disabled}"
  kinari-panel:
    backgroundColor: "{colors.kinari}"
  tag-beige:
    backgroundColor: "{colors.beige-300}"
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
  tag-beige-strong:
    backgroundColor: "{colors.beige-400}"
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
  paragraph:
    textColor: "{colors.body}"
    typography: "{typography.body-lg}"
---

# MUJI-inspired design analysis

> Unofficial design analysis written from MUJI's public website. Not affiliated with, endorsed by, or provided by Ryohin Keikaku Co., Ltd. No logos, photographs or other assets are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

MUJI (無印良品, "no-brand quality goods") applies its product philosophy to its website: nothing decorative, nothing shouting.

- **Beige and white.** Bands of unbleached-cotton beige (#F2F1ED, named "kinari" tones in the site's own variables) alternate with white. That contrast is the main structural device.
- **Square everything.** No border radius anywhere. Cards, images, notice boxes and buttons have sharp corners.
- **No shadows.** Depth does not exist; layers are separated by color and space.
- **Gray text, not black.** Body text is a cool dark gray (#3C3C43) at weight 500 for labels and 400 for paragraphs, which keeps pages soft.
- **Burgundy as a signature.** The deep MUJI red (#7F0019) appears in tiny doses, such as a floating accessibility button. Brighter red (#DC063A) is reserved for sale information.

Use this file for lifestyle retail, home goods, editorial shop pages and anything that should feel quiet and natural.

## Colors

### Brand & Accent

- **MUJI Burgundy (`{colors.brand}`, #7F0019):** the signature accent and primary button fill. 11:1 contrast with white.
- **Sale red (`{colors.sale}`, #DC063A)** and **Alert (`{colors.alert}`, #C80915):** prices on sale and error messages only.

### Surface

- **Canvas** white for cards and content.
- **Beige 100 (`{colors.beige-100}`, #F2F1ED):** section bands.
- **Kinari (`{colors.kinari}`, #F4EEDE), Beige 300 and 400:** warmer panels and tags.
- **Surface (`{colors.surface}`, #F5F5F5):** neutral notice boxes.

### Text

A cool gray scale that echoes Apple's system grays: `{colors.ink}` (#1D1D1F) for the strongest headings, `{colors.body}` (#3C3C43) for almost everything, `{colors.sub}` and `{colors.muted}` for metadata and placeholders.

### Hairlines & Borders

`{colors.rule}` (#D8D8D9) for thin rules and `{colors.hairline}` for faint dividers.

## Typography

### Font Family

Helvetica Neue for Latin letters and digits, Noto Sans JP for Japanese. Hiragino and Noto Sans TC are added here as fallbacks (MUJI also operates in Taiwan).

### Hierarchy

| Token | Size | Weight | Use |
| --- | --- | --- | --- |
| `{typography.headline}` | 22px | 700 | Section headings ("特集") |
| `{typography.title}` | 16px | 500 | Product names, prices |
| `{typography.body-lg}` | 16px | 400 | Paragraphs |
| `{typography.label}` | 14px | 500 | Card captions, links |
| `{typography.body}` | 14px | 400 | Notices |
| `{typography.caption}` | 12px | 500 | Header links, metadata |

### Principles

- One line height everywhere: 1.6.
- Captions are medium weight and sit directly under the image with no card padding beyond a few pixels.
- Never bold body copy; emphasis comes from placement.

### CJK Font Stacks

Japanese: follow [typography/ja.md](../../typography/ja.md). Traditional Chinese (MUJI Taiwan): swap Noto Sans JP for `"PingFang TC", "Noto Sans TC"` and follow [typography/zh-tw.md](../../typography/zh-tw.md).

### Note on Font Substitutes

All faces are system or free fonts.

## Layout

### Spacing System

Compact page margins (about 12px on phones) with 12px gaps between grid items; larger 24 to 40px gaps between sections.

### Grid & Container

- **Feature grid:** two columns of white cards on a beige band: a 16:9 photo, then a two-line caption.
- **Notice box:** full-width gray box with plain text and underlined links.
- **Header:** small wordmark on the left, a text link ("よくある質問（FAQ）") on the right, a thin rule below.

### Desktop Layout

Measured at 1280px on the online store's feature top page (the store was still in read-only mode):

- **Header:** 83px, white, with a thin rule below: the small wordmark on the left and an underlined 16px/500 FAQ link on the right.
- **Container:** 64px side margins (about 1137px of content).
- **Notice box:** a full-width gray box with plain text and underlined links.
- **Feature band:** a beige band holding the 特集 heading (32px/700) and a four-column grid of photo cards, 266px wide with 24px gaps. Captions are 16px/500 in #3C3C43 under each photo, two lines at most, with no card background.
- **Footer links:** plain text link lists in wide columns.

See [preview/desktop.html](preview/desktop.html). Prices under the cards in the preview are a recommendation; the measured feature cards show captions only.

### Whitespace Philosophy

Quiet rather than empty: content is dense enough to browse, but nothing is boxed, shaded or decorated.

## Elevation & Depth

None. No shadows, no overlays except modal scrims.

## Shapes

All corners are square (`{rounded.none}`), including buttons and images. The one exception on the measured page is the circular floating accessibility button.

## Motion & Micro-interaction

Not measured. Recommended: none beyond simple fades and native scrolling.

## Voice & Content Strategy

- **Tone:** plain, polite, factual. Product names describe material and use: "綿100% あったか綿インナー".
- **No hype words.** Avoid exclamation marks and superlatives.
- **Seasonal features** are named simply: "冬のスタイリング", "季節のお買い得商品".

## Components

### Feature Card

`feature-card` with `feature-image`: square-cornered white card, photo on top, 14px/500 caption below, two lines max.

### Notice Box

`notice-box`: light gray, square, 14px text, underlined dark links.

### Buttons

- **Primary (`button-primary`):** burgundy fill, white label, square corners.
- **Secondary (`button-secondary`):** white with a thin dark border, square corners.

### Prices

`price` in dark gray; `price-sale` in sale red, never both colors on the same line.

## Do's and Don'ts

- Do use beige bands and white panels to structure the page.
- Do keep every corner square.
- Do use natural, softly lit photography with neutral backgrounds.
- Don't add shadows, gradients or rounded corners.
- Don't use the burgundy as a large background.
- Don't use MUJI's wordmark or product photography.

## Responsive Behavior

### Breakpoints

Measured at 375px. The two-column feature grid holds on phones.

### Touch Targets

Keep buttons at least 48px tall even though they are flat and square.

### Collapsing Strategy

Header links reduce to the wordmark and one text link on phones.

## Agent Prompt Guide

### Quick Reference

- Main text: `{colors.ink}` #1D1D1F
- Secondary text: `{colors.sub}` #6D6D72
- Page or main surface: `{colors.canvas}` #FFFFFF
- Other roles: `{colors.brand}` #7F0019, `{colors.sale}` #DC063A, `{colors.alert}` #C80915, `{colors.body}` #3C3C43, `{colors.muted}` #9D9DA0
- Font: Noto Sans JP; see Typography for the full stack and any free substitute.
- Corners: none 0px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional lifestyle goods shop: a header, a notice box, a beige "特集" band with four product cards and prices, and two buttons. Use emoji for product images. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional lifestyle goods shop: a header, a notice box, a beige "特集" band with four product cards and prices, and two buttons. Use emoji for product images. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out MUJI's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-16 from muji.com (the Japanese online store's top page) in a 375px mobile viewport, from computed styles and the site's CSS custom properties (for example `--color-muji-red`).
- At the time of measurement the Japanese online store was in a read-only state for security maintenance, so only feature pages were available; product, cart and account pages were not measured.
- Desktop layout measured on 2026-12-18 from www.muji.com/jp/ja/special-feature/store-top/ at a 1280px viewport.

## Known Gaps

- Product detail, listing and checkout components are recommendations based on the measured tokens.
- The primary button style is inferred from the palette, not measured.
