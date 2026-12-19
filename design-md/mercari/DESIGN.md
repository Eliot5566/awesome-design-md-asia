---
version: alpha
name: Mercari-design-analysis
description: A dense, photo-first secondhand marketplace for phones. A white canvas, near-black text and one saturated red (#FF333F) that drives every primary action, from "購入手続きへ" to the save-search bar. Listings sit in a tight three-column grid of square photos with the price printed on a dark translucent pill over the image, so a user can scan dozens of items per scroll. Corners are a consistent 8px on buttons, inputs and thumbnails, size chips are fully rounded pills, and the only blue is reserved for links and info notices. Japanese text uses the Hiragino or Meiryo system faces behind Helvetica Neue for Latin and digits.

colors:
  primary: "#FF333F"
  primary-pressed: "#E32B36"
  primary-tint: "#FFDCDF"
  primary-tint-soft: "#FEF5F7"
  on-primary: "#FFFFFF"
  ink: "#222222"
  body: "#333333"
  muted: "#666666"
  muted-soft: "#949494"
  border: "#C7C7C7"
  hairline: "#E0E0E0"
  canvas: "#FFFFFF"
  surface: "#F0F0F0"
  link: "#006ED1"
  link-pressed: "#0062B8"
  info-surface: "#EFF7FF"
  info-border: "#C9E6FF"
  warning: "#EB5D00"
  warning-pressed: "#CA5000"
  price-pill: "rgba(0, 0, 0, 0.6)"
  scrim: "rgba(0, 0, 0, 0.6)"
  dark:
    primary: "#DA3E50"
    canvas: "#222222"
    surface: "#303030"
    on-surface: "#E5E5E5"
    border: "#575757"
    link: "#33A0FF"

typography:
  headline-lg:
    fontFamily: "'Helvetica Neue', Arial, 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', sans-serif"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.4
  headline-md:
    fontFamily: "'Helvetica Neue', Arial, 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', sans-serif"
    fontSize: 17px
    fontWeight: 600
    lineHeight: 1.4
  body-lg:
    fontFamily: "'Helvetica Neue', Arial, 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', sans-serif"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.4
  body-md:
    fontFamily: "'Helvetica Neue', Arial, 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.4
  label-lg:
    fontFamily: "'Helvetica Neue', Arial, 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', sans-serif"
    fontSize: 15px
    fontWeight: 600
    lineHeight: 1.25
  price:
    fontFamily: "'Helvetica Neue', Arial, 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', sans-serif"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.4
  price-currency:
    fontFamily: "'Helvetica Neue', Arial, 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', sans-serif"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 1.4
  label-sm:
    fontFamily: "'Helvetica Neue', Arial, 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', sans-serif"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 1.4
  caption:
    fontFamily: "'Helvetica Neue', Arial, 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.4
  badge:
    fontFamily: "'Helvetica Neue', Arial, 'Hiragino Kaku Gothic ProN', 'Hiragino Sans', Meiryo, 'Noto Sans JP', sans-serif"
    fontSize: 10px
    fontWeight: 600
    lineHeight: 1.4

rounded:
  sm: 4px
  md: 8px
  pill-price: 12px
  sheet: 16px
  chip: 18px
  full: 9999px

spacing:
  xxs: 2px
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  grid-gutter: 2px
  page-margin: 16px

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label-lg}"
    rounded: "{rounded.md}"
    height: 48px
  button-primary-pressed:
    backgroundColor: "{colors.primary-pressed}"
  button-secondary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.label-lg}"
    rounded: "{rounded.md}"
    height: 48px
  button-text:
    textColor: "{colors.primary}"
    typography: "{typography.label-lg}"
  button-neutral:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.body-lg}"
    rounded: "{rounded.md}"
    height: 36px
  filter-button:
    textColor: "{colors.primary}"
    typography: "{typography.label-sm}"
    rounded: "{rounded.sm}"
    height: 33px
  chip-size:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.body-md}"
    rounded: "{rounded.chip}"
    height: 36px
    padding: 4px 8px
  item-thumbnail:
    rounded: "{rounded.md}"
  price-pill:
    backgroundColor: "{colors.price-pill}"
    textColor: "{colors.on-primary}"
    typography: "{typography.price}"
    rounded: "{rounded.pill-price}"
    padding: 2px 8px
    height: 24px
  modal-card:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.sheet}"
  bottom-tab-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.badge}"
  info-notice:
    backgroundColor: "{colors.info-surface}"
    textColor: "{colors.body}"
    rounded: "{rounded.md}"
  input-field:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-lg}"
    rounded: "{rounded.md}"
    height: 44px
  input-placeholder:
    textColor: "{colors.muted-soft}"
  list-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.body-md}"
  list-meta:
    textColor: "{colors.muted}"
    typography: "{typography.caption}"
  section-surface:
    backgroundColor: "{colors.surface}"
  link-text:
    textColor: "{colors.link}"
  link-text-pressed:
    textColor: "{colors.link-pressed}"
  warning-text:
    textColor: "{colors.warning}"
  heading:
    textColor: "{colors.ink}"
    typography: "{typography.headline-lg}"
  dark-page:
    backgroundColor: "{colors.dark.canvas}"
    textColor: "{colors.dark.on-surface}"
  dark-section:
    backgroundColor: "{colors.dark.surface}"
    textColor: "{colors.dark.on-surface}"
  dark-button-primary:
    backgroundColor: "{colors.dark.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
  dark-link-text:
    textColor: "{colors.dark.link}"
---

# Mercari-inspired design analysis

> Unofficial design analysis written from Mercari's public web pages. Not affiliated with, endorsed by, or provided by Mercari, Inc. No logos, illustrations or brand assets are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

Mercari is a phone-first flea market. The UI exists to move a user from a search to a listing to checkout with as few decisions as possible, and its look follows from that:

- **Photos carry the page.** Listing results are a tight three-column grid of square photos. There is almost no chrome between items: no card borders, no titles under thumbnails in the grid, only the price on the image.
- **One red for action.** The brand red appears on the primary button, the filter control, active states and the sticky "save this search" bar. Everything else is black, gray and white.
- **Dense but calm.** Text is small (12 to 15px) and Japanese, but line height stays around 1.4 and spacing is regular, so the page reads as orderly rather than cluttered.
- **Friendly, not playful.** Corners are softly rounded (8px) everywhere. Mascot illustrations appear in onboarding and campaign modals, never inside transactional flows.

Use this file to build listing grids, search results, item detail pages, selling flows and transaction screens for a consumer marketplace that should feel like Mercari.

## Colors

### Brand & Accent

- **Mercari Red (`{colors.primary}`, #FF333F):** primary buttons, the outlined secondary button's border and label, text buttons, the filter control, selected states. Pressed state darkens to `{colors.primary-pressed}` (#E32B36).
- **Red tints (`{colors.primary-tint}`, `{colors.primary-tint-soft}`):** selected chip backgrounds and soft highlight areas, never for text.

### Surface

- **Canvas (`{colors.canvas}`, #FFFFFF):** page and card background.
- **Surface (`{colors.surface}`, #F0F0F0):** grouped list backgrounds, image placeholders, section separators.

### Text

- **Ink (`{colors.ink}`, #222222)** for the strongest headings, **Body (`{colors.body}`, #333333)** for most text, **Muted (`{colors.muted}`, #666666)** for metadata, **Muted soft (`{colors.muted-soft}`, #949494)** for placeholders and disabled labels.

### Hairlines & Borders

- **Border (`{colors.border}`, #C7C7C7):** input fields, size chips, neutral buttons.
- **Hairline (`{colors.hairline}`, #E0E0E0):** list dividers.

### Semantic

- **Link (`{colors.link}`, #006ED1):** inline links and the region or language notice. Blue is not used for buttons.
- **Info surface (`{colors.info-surface}` with `{colors.info-border}`):** informational banners.
- **Warning (`{colors.warning}`, #EB5D00):** cautions such as shipping deadlines.

### Overlays

- **Price pill (`{colors.price-pill}`, black at 60%):** sits on top of photos, so it must stay readable on any image.
- **Scrim (`{colors.scrim}`):** behind modals.

### Dark mode

The public site has a dark theme. The red shifts to a deeper, less saturated `{colors.dark.primary}` (#DA3E50), surfaces become `{colors.dark.canvas}` (#222222) and `{colors.dark.surface}` (#303030), text becomes `{colors.dark.on-surface}` (#E5E5E5), and links lighten to `{colors.dark.link}`.

### Contrast note

White text on #FF333F measures about 3.6:1. That passes WCAG AA for large or bold text (button labels at 15px/600 are borderline) but not for small regular text. Keep white-on-red to bold button labels, and never set small body text in red on white.

## Typography

### Font Family

The web product uses no custom typeface. The stack puts Helvetica Neue and Arial first so digits and Latin letters render in a neutral grotesque, then falls through to the platform Japanese face: Hiragino on Apple devices, Meiryo on Windows. Noto Sans JP is added here as the open fallback for Android and Linux.

### Hierarchy

| Token | Size | Weight | Use |
| --- | --- | --- | --- |
| `{typography.headline-lg}` | 20px | 600 | Page titles, modal titles |
| `{typography.headline-md}` | 17px | 600 | Section headers, "スニーカー の検索結果" |
| `{typography.body-lg}` | 15px | 400 | Default body, button labels in neutral buttons |
| `{typography.label-lg}` | 15px | 600 | Primary and secondary button labels |
| `{typography.body-md}` | 14px | 400 | List rows, chips |
| `{typography.price}` | 14px | 600 | Price on grid pills |
| `{typography.label-sm}` | 12px | 600 | Filter controls, small labels |
| `{typography.caption}` | 12px | 400 | Metadata |
| `{typography.badge}` | 10px | 600 | Tab bar labels, tiny badges |

### Principles

- Two weights only: 400 and 600. Bold 700 appears rarely.
- Prices are always semibold. The currency symbol is set 2px smaller than the number so the number reads first.
- Line height is about 1.4 throughout, a little tight for Japanese body text but appropriate for short UI strings. For long descriptions (item detail), raise it to 1.6 to 1.7 per [typography/ja.md](../../typography/ja.md).

### CJK Font Stacks

- Japanese (primary market): as in the tokens. Set `lang="ja"`.
- Traditional Chinese: Mercari now serves Taiwan; for zh-TW screens replace the Japanese faces with `"PingFang TC", "Noto Sans TC", "Microsoft JhengHei"` and follow [typography/zh-tw.md](../../typography/zh-tw.md).

### Line Breaking & Punctuation

- `line-break: strict;` on all Japanese text.
- Item titles in lists are clamped to two lines with an ellipsis; never break a price across lines.

### Note on Font Substitutes

All faces in the stack are system or free fonts. No substitution is needed.

## Layout

### Spacing System

Spacing runs on a 4px base with 8px as the everyday step. Page side margin is 16px. Inside the listing grid the gutter is only about 2px so photos read as one wall of products.

### Grid & Container

- **Mobile listing grid:** three columns, square images, tight 2px gutters.
- **Desktop listing grid:** more columns at the same square ratio; the page centers in a fixed-width container.
- **Detail pages:** a full-width photo carousel, then stacked sections with 16px margins.

### Desktop Layout

Measured at 1280px on a search results page (jp.mercari.com):

- **Header:** 64px, white, with a 1px bottom border: logo, a 560 x 36px search field (#F5F5F5 fill, 1px #CCCCCC border, 4px radius) holding the query as a removable chip, then ログイン, a 会員登録 button (8px radius) and a bell.
- **Two columns:** a 264px filter sidebar (絞り込み at 17px/700 in #666666, then accordion rows such as カテゴリー, ブランド, サイズ, 価格 with chevrons and hairlines) and results starting at about 340px.
- **Results header:** the H1 at 24px/700, a 販売中のみ表示 checkbox, the sort control in red, and an outlined red button (この検索条件を保存する, 12px/700, 4px radius).
- **Size chips:** 64 x 36px, 18px radius, 1px #C7C7C7 border.
- **Grid:** five columns of 159px square photos with 24px gaps; the price sits on the photo as a dark translucent pill (currency at 17px/600, number at 20px/600), and the name is 15px in #333333 on two lines below.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Whitespace goes between sections, not between items. A results page has generous space around the header, filters and chips, then a dense grid.

## Elevation & Depth

Mostly flat. Hierarchy comes from the gray surface (#F0F0F0) against white, and from hairlines. Shadows are used only for floating layers:

- Dropdowns and small popovers: `0 2px 4px rgba(0, 0, 0, 0.2)`.
- Sticky bars and sheets: `0 4px 8px rgba(0, 0, 0, 0.2)`.
- Modals: `0 0 16px rgba(0, 0, 0, 0.2)` over the 60% black scrim.

## Shapes

- 8px (`{rounded.md}`) is the default for buttons, inputs, thumbnails and modal buttons.
- Size and keyword chips are pills: 36px tall with an 18px radius.
- The price pill on photos uses a 12px radius at 24px height, effectively a pill.
- Bottom sheets and modal cards use 16px on the top corners.
- 4px is reserved for the small outlined filter control.

## Motion & Micro-interaction

Motion is minimal and functional: sheets slide up, modals fade in over the scrim, and pressed buttons darken instantly. Nothing loops. Honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Tone:** plain, polite Japanese. Sentences in です・ます form, buttons as short action phrases: `購入手続きへ`, `出品する`, `この検索条件を保存する`.
- **Terminology:** a listing is 商品, selling is 出品, the user's page is マイページ, notifications are お知らせ.
- **Numbers:** prices as `¥1,084`; the yen sign is smaller than the digits on price pills. Mark sold items on the photo itself (the preview uses a red corner label; this was not measured).
- **Empty and error states:** state what happened and give one next step, in one or two short sentences.

## Components

### Buttons

- **Primary (`button-primary`):** filled red, white 15px/600 label, 8px radius, about 48px tall in modals and full-width bars.
- **Secondary (`button-secondary`):** white with a 1px red border and red label, same size. Used as the second choice under a primary button.
- **Text (`button-text`):** red label, no container. Used as the third, least important choice.
- **Neutral (`button-neutral`):** white, gray border, dark label. Used for settings such as language and region.

A typical modal stacks all three red variants vertically: filled, outlined, text.

### Search Results Header

Title line in 17px/600 (`"<keyword> の検索結果"`), a sort control on the right in red with an icon, then a row with a checkbox ("販売中のみ表示") and the outlined `filter-button` ("絞り込み").

### Chips

`chip-size` pills scroll horizontally under the header for sizes and related keywords. White fill, gray border, 14px text. The selected chip uses the red tint background.

### Listing Grid Item

`item-thumbnail`: square photo, 8px radius. The `price-pill` sits at the bottom-left corner over the photo: black at 60%, white price in 14px/600 with the currency symbol at 12px. A heart or like count may appear on the opposite corner. No title or border in the grid view.

### Sticky Save-Search Bar

A full-width primary button pinned above the tab bar with a heart icon and "この検索条件を保存する".

### Bottom Tab Bar

White bar with line icons and 10px labels. Signed out, the public site shows ホーム, お知らせ and マイページ. The active item is dark; there is no colored indicator.

### Modal Card

White card with 16px radius, hero illustration at the top, 17 to 20px semibold title, 14px body, then stacked buttons. Close button floats outside the top-left of the card on the scrim.

### Notices

Region and language notices use a light gray bar with an info icon, a select field and a small red "続ける" button. Informational banners use `info-notice`.

## Do's and Don'ts

- Do keep red for actions and selection only. A screen should show one filled red button.
- Do let photos fill the grid edge to edge; use the price pill instead of text under the image.
- Do use 8px corners consistently on rectangular elements.
- Don't add drop shadows to listing cards.
- Don't use blue for buttons. Blue means a link.
- Don't put mascots or illustrations inside checkout or payment flows.
- Don't set small regular text in red; it fails contrast.

## Responsive Behavior

### Breakpoints

The public site serves a mobile layout on phones and a desktop layout on wide screens. The grid gains columns as width grows; the square ratio stays fixed.

### Touch Targets

Primary buttons are about 48px tall and chips 36px. Keep every tap target at least 36px tall and pad icon buttons to 44px.

### Collapsing Strategy

On mobile, filters move into a full-screen sheet behind "絞り込み", and the global navigation becomes the bottom tab bar.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #FF333F
- Main text: `{colors.ink}` #222222
- Secondary text: `{colors.muted}` #666666
- Page or main surface: `{colors.canvas}` #FFFFFF
- Other roles: `{colors.primary-pressed}` #E32B36, `{colors.primary-tint}` #FFDCDF, `{colors.primary-tint-soft}` #FEF5F7, `{colors.body}` #333333, `{colors.muted-soft}` #949494
- Font: Hiragino Kaku Gothic ProN; see Typography for the full stack and any free substitute.
- Corners: sm 4px, md 8px, pill-price 12px, sheet 16px, chip 18px, full 9999px
- Dark mode (measured): `{colors.dark.primary}` #DA3E50, `{colors.dark.canvas}` #222222, `{colors.dark.surface}` #303030, `{colors.dark.on-surface}` #E5E5E5, `{colors.dark.border}` #575757, `{colors.dark.link}` #33A0FF

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional secondhand marketplace app. Show search results for "スニーカー" with size chips, a filter button and a grid of nine items with prices in yen. Use emoji for the product photos. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional secondhand marketplace app. Show search results for "スニーカー" with size chips, a filter button and a grid of nine items with prices in yen. Use emoji for the product photos. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Mercari's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-16 from jp.mercari.com (home and search results) using computed styles in a 375px mobile viewport, in both light and dark color schemes.
- Values are what the public site rendered at that time. The native apps may differ.
- No Mercari brand guideline was used as a source.
- Desktop layout measured on 2026-12-18 from jp.mercari.com/search at a 1280px viewport in light mode. A region notice shown to overseas visitors was ignored.

## Known Gaps

- Item detail, checkout and selling flows were not measured. The components above cover the home page, search results, modals and notices only.
- Spacing tokens other than the grid gutter and page margin are approximated on a 4px base.
