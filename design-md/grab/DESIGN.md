---
version: alpha
name: Grab-design-analysis
description: Southeast Asia's everyday super app for rides, food and payments, seen through its public food-delivery site. A warm light-gray page (#F0EFEF) with white content, near-black Inter text, and one saturated Grab green (#00B14F) for the search button, promo ribbons and brand moments. Restaurant cards are image-first with a wide 16:9 photo, a small green "Promo" ribbon folded over the top-left corner, a two-line semibold name, cuisines in gray and a rating with delivery time and distance. Buttons are 48px tall with 6px corners; the marketing site adds very heavy 800-weight headlines and deep forest-green sections.

colors:
  primary: "#00B14F"
  primary-fold: "#008C3F"
  primary-text: "#00804A"
  forest: "#002E27"
  on-primary: "#FFFFFF"
  ink: "#1C1C1C"
  sub: "#676767"
  muted: "#707070"
  heading-marketing: "#242A2E"
  body-marketing: "#383E43"
  page: "#F0EFEF"
  canvas: "#FFFFFF"
  surface: "#F5F5F5"
  surface-cool: "#F7F9FB"
  border: "#C5C5C5"
  border-cool: "#E5E9F0"
  scrim: "rgba(28, 28, 28, 0.5)"
  rating-star: "#F5A623"

typography:
  display-marketing:
    fontFamily: "Inter, 'Noto Sans', 'Noto Sans Thai', 'Noto Sans SC', sans-serif"
    fontSize: 56px
    fontWeight: 800
    lineHeight: 1.14
  headline-marketing:
    fontFamily: "Inter, 'Noto Sans', 'Noto Sans Thai', 'Noto Sans SC', sans-serif"
    fontSize: 32px
    fontWeight: 800
    lineHeight: 1.25
  greeting:
    fontFamily: "Inter, 'Noto Sans', 'Noto Sans Thai', 'Noto Sans SC', sans-serif"
    fontSize: 36px
    fontWeight: 600
    lineHeight: 1.25
  headline-lg:
    fontFamily: "Inter, 'Noto Sans', 'Noto Sans Thai', 'Noto Sans SC', sans-serif"
    fontSize: 24px
    fontWeight: 600
    lineHeight: 1.33
  headline-md:
    fontFamily: "Inter, 'Noto Sans', 'Noto Sans Thai', 'Noto Sans SC', sans-serif"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.4
  title:
    fontFamily: "Inter, 'Noto Sans', 'Noto Sans Thai', 'Noto Sans SC', sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.5
  card-title:
    fontFamily: "Inter, 'Noto Sans', 'Noto Sans Thai', 'Noto Sans SC', sans-serif"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.43
  body:
    fontFamily: "Inter, 'Noto Sans', 'Noto Sans Thai', 'Noto Sans SC', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.43
  button:
    fontFamily: "Inter, 'Noto Sans', 'Noto Sans Thai', 'Noto Sans SC', sans-serif"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.43
  button-sm:
    fontFamily: "Inter, 'Noto Sans', 'Noto Sans Thai', 'Noto Sans SC', sans-serif"
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.43
  meta:
    fontFamily: "Inter, 'Noto Sans', 'Noto Sans Thai', 'Noto Sans SC', sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.5
  ribbon:
    fontFamily: "Inter, 'Noto Sans', 'Noto Sans Thai', 'Noto Sans SC', sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.67

rounded:
  xs: 2px
  sm: 4px
  md: 6px
  lg: 16px
  xl: 20px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  xxl: 32px
  page-margin: 16px

components:
  page:
    backgroundColor: "{colors.page}"
    textColor: "{colors.ink}"
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    height: 48px
  button-secondary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.sub}"
    typography: "{typography.button-sm}"
    rounded: "{rounded.md}"
    height: 48px
  button-login:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.sub}"
    typography: "{typography.meta}"
    rounded: "{rounded.sm}"
    height: 28px
  greeting:
    textColor: "{colors.ink}"
    typography: "{typography.greeting}"
  section-title:
    textColor: "{colors.ink}"
    typography: "{typography.headline-lg}"
  restaurant-card:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.sm}"
  restaurant-photo:
    rounded: "{rounded.sm}"
  restaurant-name:
    textColor: "{colors.ink}"
    typography: "{typography.card-title}"
  restaurant-meta:
    textColor: "{colors.sub}"
    typography: "{typography.meta}"
  promo-ribbon:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.ribbon}"
    rounded: "{rounded.xs}"
    height: 20px
  promo-ribbon-fold:
    backgroundColor: "{colors.primary-fold}"
  rating:
    textColor: "{colors.ink}"
    typography: "{typography.body}"
  rating-icon:
    textColor: "{colors.rating-star}"
  input-search:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.title}"
    rounded: "{rounded.md}"
    height: 48px
  chip:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.xl}"
  link-green:
    textColor: "{colors.primary-text}"
    typography: "{typography.title}"
  marketing-hero:
    textColor: "{colors.heading-marketing}"
    typography: "{typography.display-marketing}"
  marketing-headline:
    textColor: "{colors.heading-marketing}"
    typography: "{typography.headline-marketing}"
  marketing-body:
    backgroundColor: "{colors.surface-cool}"
    textColor: "{colors.body-marketing}"
  marketing-dark-band:
    backgroundColor: "{colors.forest}"
    textColor: "{colors.on-primary}"
  modal-scrim:
    backgroundColor: "{colors.scrim}"
  muted-text:
    textColor: "{colors.muted}"
  card-title-md:
    textColor: "{colors.ink}"
    typography: "{typography.headline-md}"
---

# Grab-inspired design analysis

> Unofficial design analysis written from Grab's public websites (grab.com and the GrabFood web ordering site). Not affiliated with, endorsed by, or provided by Grab Holdings. No logos, photography, illustrations or other brand assets are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

Grab is the super app for rides, food and payments across Singapore, Malaysia, Indonesia, Thailand, Vietnam and the Philippines. Its public web surfaces show a practical, appetite-first style:

- **Green means Grab.** One saturated green (`{colors.primary}`, #00B14F) is the brand's whole palette on screen: the search button, promo ribbons, active states.
- **Photos sell the food.** Restaurant cards lead with a wide photo; text below is small and quiet.
- **Warm gray page.** The food site sits on a slightly warm light gray (#F0EFEF) with white panels, not a cool blue-gray.
- **Plain Inter.** One neutral sans-serif in four weights. The marketing site pushes headlines to weight 800; product UI stays at 600 and below.
- **Multilingual and multi-currency.** The same layouts carry English, Bahasa Indonesia, Thai, Vietnamese and Chinese restaurant names, and six currencies.

Use this file for food delivery, local commerce, ride or service-booking screens for a Southeast Asian audience.

## Colors

### Brand & Accent

- **Grab Green (`{colors.primary}`, #00B14F):** primary buttons, promo ribbons, selected states.
- **Fold green (`{colors.primary-fold}`, #008C3F):** the darker triangle where the promo ribbon folds over the card edge.
- **Text green (`{colors.primary-text}`, #00804A):** green text and links on white. Use this instead of the brand green for any text.
- **Forest (`{colors.forest}`, #002E27):** dark bands and headings on the marketing site.

### Surface

- **Page (`{colors.page}`, #F0EFEF):** food site background.
- **Canvas:** cards, header, inputs.
- **Surface (`{colors.surface}`, #F5F5F5) and Surface cool (`{colors.surface-cool}`, #F7F9FB):** chips and marketing sections.

### Text

- **Ink (`{colors.ink}`, #1C1C1C):** names, headings, ratings.
- **Sub (`{colors.sub}`, #676767):** cuisines, time and distance, secondary buttons.
- Marketing pages use slightly cooler near-blacks: `{colors.heading-marketing}` (#242A2E) and `{colors.body-marketing}` (#383E43).

### Hairlines & Borders

- **Border (`{colors.border}`, #C5C5C5)** on inputs; **Border cool (`{colors.border-cool}`, #E5E9F0)** between marketing tiles.

### Contrast note

White on #00B14F measures about 2.8:1, below WCAG AA even for large text. Grab uses it with bold 16px labels. For AA, keep the green as the fill but consider the darker `{colors.primary-fold}` (#008C3F, about 4.4:1) for buttons, and use `{colors.primary-text}` for green text. `{colors.rating-star}` is a recommendation; the measured pages draw the star as an icon.

## Typography

### Font Family

Inter for everything on both sites. It covers Latin, Vietnamese diacritics and Greek/Cyrillic but not Thai or Chinese, so the stack here adds Noto Sans Thai and Noto Sans SC as fallbacks for restaurant names in those scripts (Singapore listings mix English and Simplified Chinese, for example a bilingual restaurant name).

### Hierarchy

| Token | Size | Weight | Use |
| --- | --- | --- | --- |
| `{typography.display-marketing}` | 56px | 800 | Marketing hero |
| `{typography.headline-marketing}` | 32px | 800 | Marketing section headings |
| `{typography.greeting}` | 36px | 600 | Food site greeting ("Good Afternoon") |
| `{typography.headline-lg}` | 24px | 600 | Section titles |
| `{typography.headline-md}` | 20px | 600 | Sub-sections |
| `{typography.title}` | 16px | 600 | Large card titles, inputs |
| `{typography.card-title}` | 14px | 600 | Restaurant names (two lines max) |
| `{typography.body}` | 14px | 400 | Body, ratings |
| `{typography.button}` | 16px | 700 | Primary button |
| `{typography.button-sm}` | 14px | 700 | Secondary buttons |
| `{typography.meta}` | 12px | 400 | Cuisines, time and distance |
| `{typography.ribbon}` | 12px | 500 | Promo ribbon |

### Principles

- Product text tops out at 600; 800 is for marketing only.
- Buttons are bolder (700) than headings (600).
- Restaurant names wrap to two lines; cuisines and the time line stay on one.

### Southeast Asian scripts

For Thai, Vietnamese and Indonesian screens follow [typography/th.md](../../typography/th.md), [typography/vi.md](../../typography/vi.md) and [typography/id.md](../../typography/id.md). Thai in particular needs more line height than the 1.43 used here.

### Note on Font Substitutes

Inter is free (SIL OFL). No substitution needed for Latin text.

## Layout

### Spacing System

4px base with 8, 12, 16, 24 and 32px steps; 16px page margin on mobile.

### Grid & Container

- **Food home:** greeting and location search at the top, then horizontal carousels of restaurant cards under section titles ("GrabFood Promo in Singapore").
- **Restaurant card:** about 206px wide, photo at roughly 16:9 on top, then name, cuisines, and a rating row.
- **Marketing site:** large hero photo, then service tiles (Deliveries, Food, Mart, Express, Insurance) each with an icon, a green title and one line of description.

### Desktop Layout

Measured at 1280px on food.grab.com/sg/en:

- **Header:** 88px, transparent over the hero photo: white wordmark, a Mart / Food pill toggle, and white cart and Login/Sign Up buttons on the right.
- **Hero:** a full-width food photo about 415px tall with a white floating panel on the left: greeting at 20px/600, headline at 36px/600 (48px line height), a 310 x 48px location field (#F5F5F5, 4px radius) and a 310 x 48px green Search button (6px radius, white 16px/700).
- **Content:** 40px side padding. Section titles at 36px/600, with the city name in green.
- **Restaurant cards:** four per row, each about 278px wide; a 278 x 153px photo with 8px corners, a green Promo tag on the top left (12px/500, flat left edge, 2px right corners), the name at 18px/600, cuisines and the rating/time/distance line at 14px in #676767.
- **Section button:** a full-width outlined button (See all promotions), 48px tall, 6px radius, 14px/700 gray label.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Generous around the greeting and section titles; tight inside cards so a phone shows more than one card per carousel row, hinting that it scrolls.

## Elevation & Depth

Mostly flat with very light shadows on floating elements, for example `0 1px 4px rgba(0, 0, 0, 0.12)` under the header. Cards rely on the white-on-gray contrast.

## Shapes

- 4px for cards, photos and small buttons.
- 6px for the 48px primary and secondary buttons and the search field.
- 2px on the right side of promo ribbons, which are square on the folded left edge.
- 16 to 20px for chips and promotional tiles.

## Motion & Micro-interaction

Not measured. Recommended: carousels scroll natively with snap, buttons darken on press, and nothing autoplays. Honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Tone:** warm and direct, in plain English or the local language: "Good Afternoon", "Let's explore good food near you."
- **Promo first:** the word "Promo" on a ribbon, never a paragraph.
- **Meta line format:** `36 mins  •  1.9 km`, a bullet with spaces between time and distance.
- **Ratings:** one decimal (`4.6`) next to a star icon.
- **Currency:** the local format per market (S$, RM, Rp, ฿, ₫, ₱); see the typography files for number formats.

## Components

### Buttons

- **Primary (`button-primary`):** 48px, 6px radius, green fill, white 16px/700 label.
- **Secondary (`button-secondary`):** 48px, white with a gray border and gray 14px/700 label ("See all promotions").
- **Login (`button-login`):** small 28px white button with 4px radius in the header.

### Location Search

Large greeting, a short invitation line, a white `input-search` field and a full-width green search button.

### Restaurant Card

`restaurant-photo` on top with a `promo-ribbon` over the top-left corner: a 20px green tag with white "Promo" text, square on the left where a darker `promo-ribbon-fold` triangle shows it wrapping around the card edge. Below: `restaurant-name` (two lines), `restaurant-meta` cuisines, then a row with a star, the rating, and "36 mins • 1.9 km".

### Service Tiles (marketing)

Icon, green title in 16px/600 (`link-green`) and one line of description, separated by cool hairlines.

## Do's and Don'ts

- Do let food photos lead and keep card text short.
- Do use the green for one action and the promo ribbon, not for text.
- Do keep product weights at 600 or below.
- Don't put the brand green behind small white text.
- Don't use Grab's illustrations, motorbike photography or logo; use your own imagery.
- Don't assume one currency or language; layouts must fit long Indonesian and Vietnamese strings.

## Responsive Behavior

### Breakpoints

Measured at a 375px phone width. Carousels hold their card width and scroll horizontally; wider screens show more cards per row.

### Touch Targets

Buttons and search are 48px tall. The header login button is only 28px; pad it for touch.

### Collapsing Strategy

On phones, the top navigation collapses to a menu icon and search icon; services become a vertical list of tiles.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #00B14F
- Main text: `{colors.ink}` #1C1C1C
- Secondary text: `{colors.sub}` #676767
- Page or main surface: `{colors.page}` #F0EFEF
- Other roles: `{colors.primary-fold}` #008C3F, `{colors.primary-text}` #00804A, `{colors.forest}` #002E27, `{colors.muted}` #707070, `{colors.heading-marketing}` #242A2E
- Font: Inter; see Typography for the full stack and any free substitute.
- Corners: xs 2px, sm 4px, md 6px, lg 16px, xl 20px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional food delivery app in Bahasa Indonesia: a greeting, a delivery address field with a search button, and a row of restaurant cards with promo labels, cuisines, rating, time and distance. Use emoji for food photos. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional food delivery app in Bahasa Indonesia: a greeting, a delivery address field with a search button, and a row of restaurant cards with promo labels, cuisines, rating, time and distance. Use emoji for food photos. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Grab's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-16 from food.grab.com/sg/en (food delivery home) and grab.com/sg (marketing) in a 375px mobile viewport, from computed styles.
- A cookie consent banner from a third-party vendor appears on grab.com; its colors were excluded.
- The Grab app was not measured.
- Desktop layout measured on 2026-12-18 from food.grab.com/sg/en at a 1280px viewport.

## Known Gaps

- Ride booking, GrabPay and checkout screens are app-only or behind sign-in and were not measured.
- `{colors.rating-star}`, motion and the Thai/Chinese fallbacks in the font stack are recommendations.
