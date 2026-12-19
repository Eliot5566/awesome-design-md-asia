---
version: alpha
name: Traveloka-design-analysis
description: Southeast Asia's largest travel booking app, seen through its Indonesian mobile website. A light gray page (#F2F3F3) with white cards in 10px corners, deep blue-black text (#03121A) at medium weight 500, and Traveloka Blue (#0194F3) for the header, active tab and every booking action. A grid of round service icons (Hotels, Flights, Trains, Attractions...) leads the home page, followed by horizontally scrolling coupon cards with "Claim" buttons and small colored badges. Typography is compact, with 14px medium for almost everything, 16px bold for titles, 10px semibold for tags.

colors:
  primary: "#0194F3"
  primary-bright: "#0A9AF2"
  link: "#0071CE"
  primary-deep: "#024590"
  primary-tint: "#D1F0FF"
  on-primary: "#FFFFFF"
  orange: "#FD5D1C"
  green: "#05A569"
  green-strong: "#029D24"
  pink: "#FF4581"
  red: "#D32D55"
  yellow: "#FFC629"
  cream: "#FFF1CE"
  ink: "#03121A"
  body: "#242628"
  sub: "#4F5254"
  muted: "#707577"
  disabled: "#A2A6A8"
  border-strong: "#C1C4C6"
  border: "#E8EAEB"
  page: "#F2F3F3"
  surface: "#F7F9FA"
  surface-soft: "#FAFAFA"
  canvas: "#FFFFFF"

typography:
  headline:
    fontFamily: "'Plus Jakarta Sans', 'Noto Sans', 'Noto Sans Thai', -apple-system, 'Segoe UI', Roboto, Arial, sans-serif"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.17
  title:
    fontFamily: "'Plus Jakarta Sans', 'Noto Sans', 'Noto Sans Thai', -apple-system, 'Segoe UI', Roboto, Arial, sans-serif"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.25
  button:
    fontFamily: "'Plus Jakarta Sans', 'Noto Sans', 'Noto Sans Thai', -apple-system, 'Segoe UI', Roboto, Arial, sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.25
  body:
    fontFamily: "'Plus Jakarta Sans', 'Noto Sans', 'Noto Sans Thai', -apple-system, 'Segoe UI', Roboto, Arial, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.43
  label:
    fontFamily: "'Plus Jakarta Sans', 'Noto Sans', 'Noto Sans Thai', -apple-system, 'Segoe UI', Roboto, Arial, sans-serif"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 1.33
  caption:
    fontFamily: "'Plus Jakarta Sans', 'Noto Sans', 'Noto Sans Thai', -apple-system, 'Segoe UI', Roboto, Arial, sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.33
  tag:
    fontFamily: "'Plus Jakarta Sans', 'Noto Sans', 'Noto Sans Thai', -apple-system, 'Segoe UI', Roboto, Arial, sans-serif"
    fontSize: 10px
    fontWeight: 600
    lineHeight: 1.2

rounded:
  sm: 4px
  md: 6px
  lg: 8px
  xl: 10px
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
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
  search-field:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.muted}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    height: 40px
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    height: 40px
  button-secondary:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    height: 32px
  button-promo:
    backgroundColor: "{colors.orange}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
  service-icon:
    backgroundColor: "{colors.primary-tint}"
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
    rounded: "{rounded.full}"
  section-title:
    textColor: "{colors.ink}"
    typography: "{typography.headline}"
  card:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xl}"
  card-title:
    textColor: "{colors.ink}"
    typography: "{typography.title}"
  card-body:
    textColor: "{colors.sub}"
    typography: "{typography.caption}"
  coupon-tag:
    backgroundColor: "{colors.primary-tint}"
    textColor: "{colors.primary-deep}"
    typography: "{typography.tag}"
    rounded: "{rounded.sm}"
  badge-green:
    backgroundColor: "{colors.green}"
    textColor: "{colors.on-primary}"
    typography: "{typography.tag}"
    rounded: "{rounded.sm}"
  badge-pink:
    backgroundColor: "{colors.pink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.tag}"
    rounded: "{rounded.sm}"
  price:
    textColor: "{colors.orange}"
    typography: "{typography.title}"
  link-text:
    textColor: "{colors.link}"
    typography: "{typography.label}"
  bottom-tab-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.muted}"
    typography: "{typography.tag}"
  bottom-tab-active:
    textColor: "{colors.primary}"
  promo-strip:
    backgroundColor: "{colors.cream}"
    textColor: "{colors.body}"
    typography: "{typography.caption}"
  error-text:
    textColor: "{colors.red}"
  success-text:
    textColor: "{colors.green-strong}"
  rating-star:
    textColor: "{colors.yellow}"
  disabled-text:
    textColor: "{colors.disabled}"
  input-outline:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.ink}"
  bright-chip:
    backgroundColor: "{colors.primary-bright}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label}"
    rounded: "{rounded.full}"
---

# Traveloka-inspired design analysis

> Unofficial design analysis written from Traveloka's public mobile website. Not affiliated with, endorsed by, or provided by Traveloka. No logos, illustrations, photos or proprietary fonts are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

Traveloka books flights, hotels, trains, attractions and more across Indonesia, Thailand, Vietnam, Malaysia, Singapore and the Philippines. Its mobile web looks like a compact, cheerful utility:

- **Blue for booking.** Traveloka Blue (#0194F3) fills the header and every booking or claim action.
- **Services up front.** The home page starts with a grid of round service icons with short labels.
- **Coupons everywhere.** Horizontally scrolling coupon cards ("Discount up to IDR 300K", "Claim") with small colored tags.
- **Medium-weight text.** Almost all text is 14px at weight 500 in a deep blue-black (#03121A), which keeps dense screens legible.
- **Gray page, white cards.** A light gray page with white 10px-rounded cards, and light shadows only on floating elements.

Use this file for travel booking, ticketing and coupon-heavy consumer apps in Southeast Asia.

## Colors

### Brand & Accent

- **Traveloka Blue (`{colors.primary}`, #0194F3):** header, primary buttons, active tab.
- **Link blue (`{colors.link}`, #0071CE):** text links; use it for blue text because it reaches 4.9:1 on white.
- **Deep blue (`{colors.primary-deep}`)** on **Light blue (`{colors.primary-tint}`)**: coupon tags and service icon backgrounds.
- **Orange (`{colors.orange}`, #FD5D1C):** app-download and promotional calls to action, and prices.
- **Green, Pink, Red, Yellow:** small badges (discounts, new, errors, ratings), never large areas.

### Surface

- **Page (`{colors.page}`, #F2F3F3)**, **Canvas** white cards, **Surface (`{colors.surface}`)** for secondary buttons, **Cream (`{colors.cream}`)** for promo strips.

### Text

- **Ink (`{colors.ink}`, #03121A):** nearly all text.
- **Body, Sub, Muted, Disabled:** `#242628`, `#4F5254`, `#707577`, `#A2A6A8`.

### Hairlines & Borders

`{colors.border}` (#E8EAEB) for card outlines and dividers; `{colors.border-strong}` for inputs.

### Contrast note

White on #0194F3 is about 3.2:1 and white on the orange about 3.1:1: acceptable for 16px semibold button labels, not for small text. Use `{colors.link}` for blue text.

## Typography

### Font Family

Traveloka uses a proprietary typeface (Godwit) with Noto Sans fallbacks. Replace it with **Plus Jakarta Sans** (SIL OFL), a geometric sans-serif designed for Jakarta, or Noto Sans. Add Noto Sans Thai for Thai screens.

### Hierarchy

| Token | Size | Weight | Use |
| --- | --- | --- | --- |
| `{typography.headline}` | 24px | 700 | Section titles |
| `{typography.title}` | 16px | 700 | Card titles, prices |
| `{typography.button}` | 16px | 600 | Buttons |
| `{typography.body}` | 14px | 500 | Default text |
| `{typography.label}` | 12px | 600 | Small labels, links |
| `{typography.caption}` | 12px | 500 | Service labels, card details |
| `{typography.tag}` | 10px | 600 | Tags, badges, tab bar labels |

### Principles

- Weight 500 is the body default, not 400.
- Tags are 10px semibold; keep them to two or three words.
- Line heights are tight (1.17 to 1.43); raise them for Thai per [typography/th.md](../../typography/th.md).

### Southeast Asian scripts

Indonesian is the measured language. Follow [typography/id.md](../../typography/id.md) for currency (`IDR 300K` in English UI, `Rp300 rb` in Indonesian) and [typography/th.md](../../typography/th.md) / [typography/vi.md](../../typography/vi.md) for Thai and Vietnamese markets.

### Note on Font Substitutes

Plus Jakarta Sans or Noto Sans in place of Godwit.

## Layout

### Spacing System

4px base; 16px page margins; 8 to 12px gaps between cards in carousels.

### Grid & Container

- **Top:** an app-download strip, then the blue header with search and Log In / Register buttons.
- **Service grid:** round icons with labels in rows of four or five.
- **Coupon carousels:** horizontally scrolling white cards with a tag, a title, a detail line and a "Claim" button.
- **Bottom tab bar:** Home, Saved, My Booking, My Account.

### Desktop Layout

Measured at 1280px on traveloka.com/en-id:

- **Header:** over a full-bleed hero photo. Wordmark on the left; currency and language, Deals, Get App, For Business, Support and Bookings in the middle; a light `Log In` pill (#024590 text, 16px/600) and a blue `Register` pill on the right. A second row lists every product (Hotels, Flights, Trains, Bus & Travel, Airport Transfer, Car Rental, Things to Do) at 14px/500 in white.
- **Hero:** the H1 centered at 32px/700 in white, then a white search panel (12px radius, 1222px wide) with product tabs (the selected one a blue pill), sub-filter chips (All, Hotels, Villa, Apartment) and a row of labeled fields ending in a blue square search button.
- **Container:** 1200px.
- **Sections:** titles at 24px/700 in #434343; a promo banner carousel (400 x 208px, three visible) and deal cards 300px wide with the route at 16px/600 and the price at 16px/600 in orange #F96D01.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Compact. Many small elements, separated by white cards on gray rather than by large gaps.

## Elevation & Depth

Light shadows tinted with the ink color: `0 2px 5px rgba(3, 18, 26, 0.15)` for cards that float, `0 8px 16px rgba(3, 18, 26, 0.2)` for sheets and pop-ups.

## Shapes

- 10px on cards, 6px on buttons and inputs, full pills on promo buttons and chips.
- Coupon tags have one square corner (`4px 4px 4px 0`), like a label.
- Bottom sheets round the top corners more than the bottom (`20px 20px 6px 6px`).

## Motion & Micro-interaction

Not measured. Recommended: carousels with scroll snap, sheets that slide up, quick press feedback on buttons.

## Voice & Content Strategy

- **Tone:** upbeat and promotional, in the local language or English: "Download the app and save!", "Get up to 10% off your trip".
- **Codes and amounts in caps:** promo codes like `JALANYUK`, amounts like `IDR 300K`.
- **Short buttons:** "Claim", "Download", "Log In".

## Components

### Header

Blue `header` with a hamburger menu, a white `search-field`, and two compact buttons (Log In outlined, Register filled light).

### Service Icon

`service-icon`: a round tinted icon with a 12px label below ("Hotels", "Flights", "Trains").

### Coupon Card

White `card` with a `coupon-tag` on top, `card-title` ("Discount up to IDR 300K"), `card-body` ("First Flight Booking"), and a blue "Claim" button.

### Bottom Tab Bar

Four icons with 10px labels; the active item is blue.

## Do's and Don'ts

- Do use blue for booking actions and orange for promotions.
- Do keep body text at 14px medium.
- Do give coupon tags a label shape with one square corner.
- Don't use Traveloka's logo, illustrations or the Godwit typeface.
- Don't put small white text on blue or orange.

## Responsive Behavior

### Breakpoints

Measured at 375px and at 1280px. Phones get the service-icon grid and bottom tab bar; wide screens get the two-row header and the large search panel described under Desktop Layout.

### Touch Targets

Buttons are 32 to 40px tall on the measured page; prefer 44px for primary actions.

### Collapsing Strategy

The full product menu collapses into the service grid and a hamburger menu.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #0194F3
- Main text: `{colors.ink}` #03121A
- Secondary text: `{colors.sub}` #4F5254
- Page or main surface: `{colors.page}` #F2F3F3
- Other roles: `{colors.primary-bright}` #0A9AF2, `{colors.link}` #0071CE, `{colors.primary-deep}` #024590, `{colors.primary-tint}` #D1F0FF, `{colors.orange}` #FD5D1C
- Font: Plus Jakarta Sans; see Typography for the full stack and any free substitute.
- Corners: sm 4px, md 6px, lg 8px, xl 10px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML home page for a fictional travel booking app in Bahasa Indonesia: promo strip, header with search and sign-in buttons, a grid of eight service icons, a coupon section with two cards and a bottom tab bar. Follow DESIGN.md."
- Desktop page: "Build a single mobile HTML home page for a fictional travel booking app in Bahasa Indonesia: promo strip, header with search and sign-in buttons, a grid of eight service icons, a coupon section with two cards and a bottom tab bar. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Traveloka's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-16 from traveloka.com/en-id (Indonesia, English) in a 375px mobile viewport, from computed styles. An app-download pop-up was open during measurement; its own styles were included only where they repeat site-wide values.
- The Traveloka app and booking flows were not measured.
- Desktop layout measured on 2026-12-18 from traveloka.com/en-id at a 1280px viewport. A sign-in prompt that appeared was ignored.

## Known Gaps

- Search results, hotel detail and checkout pages were not measured.
- Some color roles (pink, red, yellow) are inferred from where the site's variables are used.
- Plus Jakarta Sans is a recommendation, not what the site uses.
