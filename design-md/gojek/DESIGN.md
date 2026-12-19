---
version: alpha
name: Gojek-design-analysis
description: Indonesia's ride-hailing, food and payments super app, as its public website presents it. Bold green (#00AA13) for the brand, a deeper green (#00880D) for pill buttons, deep navy (#101820) sections alternating with white ones, and big rounded cards in one strong color per service line, green for transport, red for food and shopping, purple for business. Headlines are wide, extra-bold and set large; body copy is plain 16px. Shapes are generous, with 24px card corners and fully round buttons.

colors:
  primary: "#00AA13"
  primary-strong: "#00880D"
  on-primary: "#FFFFFF"
  transport: "#008C15"
  transport-light: "#00AA13"
  food: "#AF272F"
  food-light: "#EE2737"
  business: "#80276C"
  business-light: "#93328E"
  navy: "#101820"
  navy-soft: "#182430"
  on-navy: "#FFFFFF"
  ink: "#000000"
  muted: "#696969"
  canvas: "#FFFFFF"
  divider-on-navy: "#3A4148"

typography:
  display:
    fontFamily: "'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
    fontSize: 36px
    fontWeight: 800
    lineHeight: 1.5
  headline:
    fontFamily: "'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
    fontSize: 28px
    fontWeight: 700
    lineHeight: 1.29
  title:
    fontFamily: "'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.33
  nav:
    fontFamily: "'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.78
  button:
    fontFamily: "'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.5
  body:
    fontFamily: "'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
  caption:
    fontFamily: "'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.5

rounded:
  sm: 2px
  md: 24px
  lg: 32px
  xl: 40px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  section: 64px
  page-margin: 20px

components:
  button-primary:
    backgroundColor: "{colors.primary-strong}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    height: 44px
  button-on-navy:
    backgroundColor: "{colors.primary-strong}"
    textColor: "{colors.on-navy}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    height: 44px
  page:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
  navy-section:
    backgroundColor: "{colors.navy}"
    textColor: "{colors.on-navy}"
  navy-hero:
    backgroundColor: "{colors.navy-soft}"
    textColor: "{colors.on-navy}"
  header:
    backgroundColor: "{colors.navy}"
    textColor: "{colors.on-navy}"
    typography: "{typography.nav}"
    height: 100px
  display-heading:
    textColor: "{colors.ink}"
    typography: "{typography.display}"
  stat-number:
    textColor: "{colors.ink}"
    typography: "{typography.headline}"
  card-title:
    textColor: "{colors.ink}"
    typography: "{typography.title}"
  body-text:
    textColor: "{colors.ink}"
    typography: "{typography.body}"
  service-card-transport:
    backgroundColor: "{colors.transport}"
    textColor: "{colors.on-primary}"
    typography: "{typography.title}"
    rounded: "{rounded.md}"
    padding: 32px
  service-card-transport-art:
    backgroundColor: "{colors.transport-light}"
    rounded: "{rounded.md}"
  service-card-food:
    backgroundColor: "{colors.food}"
    textColor: "{colors.on-primary}"
    typography: "{typography.title}"
    rounded: "{rounded.md}"
    padding: 32px
  service-card-food-art:
    backgroundColor: "{colors.food-light}"
    rounded: "{rounded.md}"
  service-card-business:
    backgroundColor: "{colors.business}"
    textColor: "{colors.on-primary}"
    typography: "{typography.title}"
    rounded: "{rounded.md}"
    padding: 32px
  service-card-business-art:
    backgroundColor: "{colors.business-light}"
    rounded: "{rounded.md}"
  carousel-dot-active:
    backgroundColor: "{colors.primary}"
    rounded: "{rounded.full}"
    size: 8px
  link-green:
    textColor: "{colors.primary}"
    typography: "{typography.caption}"
  muted-text:
    textColor: "{colors.muted}"
    typography: "{typography.caption}"
  panel-large:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xl}"
  panel:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
  tag:
    rounded: "{rounded.sm}"
  divider-navy:
    backgroundColor: "{colors.divider-on-navy}"
    height: 1px
---

# Gojek-inspired design analysis

> Unofficial design analysis written from Gojek's public website (www.gojek.com, Indonesian edition). Not affiliated with, endorsed by, or provided by GoTo Group or Gojek. No logos, illustrations, driver photos or brand fonts are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

Gojek started with motorbike taxis in Jakarta and grew into a super app for rides, food, shopping and payments. Its website is louder than most Asian product sites:

- **Green is the brand, a deeper green is the button.** The bright Gojek green (#00AA13) shows up in carousel dots, links and art panels. Buttons use a darker green (#00880D) so white text stays readable.
- **Navy and white sections.** The header and several sections are deep navy (#101820 and #182430) with white text, alternating with plain white sections.
- **One color per service line.** Large rounded cards are solid green for transport and logistics, red for food and shopping, and purple for business, each paired with a lighter shade of the same hue.
- **Big, wide, extra-bold headlines.** Section headlines are 36px at weight 800 in a wide display face; numbers like `3 juta` are 28px bold.
- **Round everything.** 24px card corners, 32 to 96px corners on large panels, and fully round buttons.

Use this file for Indonesian and Southeast Asian consumer apps, super-app home screens, landing pages and partner recruitment pages.

## Colors

### Brand & Accent

- **Gojek green (`{colors.primary}`, #00AA13):** brand color for dots, links, accent panels. White on it is only 3.1:1, so do not use it behind small white text.
- **Button green (`{colors.primary-strong}`, #00880D):** every measured pill button. White on it is 4.6:1.

### Service Lines

| Service line | Card | Art panel |
| --- | --- | --- |
| Transport and logistics | `{colors.transport}` #008C15 | `{colors.transport-light}` #00AA13 |
| Food and shopping | `{colors.food}` #AF272F | `{colors.food-light}` #EE2737 |
| Business | `{colors.business}` #80276C | `{colors.business-light}` #93328E |

The darker shade holds the white title; the lighter one sits behind the illustration. Keep this pairing if you add more lines. White on the transport green (#008C15) is 4.4:1, fine for the 24px bold titles used there but not for small text.

### Surface

- **Canvas (`{colors.canvas}`):** white sections.
- **Navy (`{colors.navy}`, #101820):** header and dark sections. **Navy soft (`{colors.navy-soft}`, #182430):** the hero section.

### Text

- **Ink (`{colors.ink}`):** pure black on white sections.
- **White (`{colors.on-navy}`):** on navy and on service cards.
- **Muted (`{colors.muted}`, #696969):** small print.

## Typography

### Font Family

- Gojek uses two proprietary faces: a wide display face for headlines (served as `gotoSansExtended`) and a sans for everything else (served as `rupaSansApp`). Neither is free to use.
- Substitute **Plus Jakarta Sans** (SIL OFL), a typeface commissioned for Jakarta, for both. Use weight 800 for display headlines to get close to the wide, heavy look.

### Hierarchy

| Token | Size | Weight | Line height | Use |
| --- | --- | --- | --- | --- |
| `{typography.display}` | 36px | 800 | 1.5 | Section headlines ("Skala kami") |
| `{typography.headline}` | 28px | 700 | 1.29 | Stat numbers ("3 juta") and sub-headlines |
| `{typography.title}` | 24px | 700 | 1.33 | Card titles, service card titles |
| `{typography.nav}` | 18px | 600 | 1.78 | Header navigation |
| `{typography.button}` | 16px | 600 | 1.5 | Buttons |
| `{typography.body}` | 16px | 400 | 1.5 | Body |
| `{typography.caption}` | 13px | 400 | 1.5 | Small print, links |

### Principles

- Headlines are big and extra-bold; body is regular. There is little in between.
- Stats are set as a large bold number with a plain sentence below it.
- Body copy stays at 16px even on dense sections.

### Script Notes

- Indonesian uses the Latin alphabet, so no CJK rules apply. Follow [typography/id.md](../../typography/id.md) for number, currency and date formats.
- Indonesian words are long (`Transportasi`, `Perusahaan`); leave room in buttons and avoid fixed-width labels.

### Note on Font Substitutes

Replace both Gojek fonts with Plus Jakarta Sans. Do not use Gojek's logo, driver illustrations or service icons.

## Layout

### Spacing System

8px base. Recommended: 32px padding inside service cards (measured cards are 311 x 350px at desktop), 24px gaps between cards, 64px between sections.

### Grid & Container

- **Desktop:** centered content about 800px wide for text, three service cards in a row.
- **Mobile (recommended):** single column, cards full width, 20px page margins, sections alternating navy and white.
- **Header:** 100px tall navy bar on desktop with 18px semibold white links.

### Desktop Layout

Measured on www.gojek.com/id-id/ at a 1024px viewport:

- **Header:** 100px, navy (#101820), with 18px/600 white links and a green `Gabung` pill on the right.
- **Hero:** a navy-soft (#182430) section with a 36px/800 headline.
- **Service cards:** three in a row, 311 x 350px, 24px corners, each in its service-line color pair.
- **Stats:** 28px bold numbers over 16px lines, in a row.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Generous. Each section has one headline and one idea, with lots of room around it.

## Elevation & Depth

Mostly flat color blocks. Measured shadows are soft and even, for example `0 0 10px rgba(16, 24, 32, 0.2)` and `0 0 14px rgba(16, 24, 32, 0.14)`, plus a colored glow (`0 0 32px 10px` in a light tint of the card's hue) behind some illustration cards.

## Shapes

- 24px (`{rounded.md}`) on service cards.
- 32px and 40px (`{rounded.lg}`, `{rounded.xl}`) on large panels, sometimes only on the bottom corners.
- Fully round (`{rounded.full}`) on buttons (measured as 96px on 44px buttons) and carousel dots.
- 2px (`{rounded.sm}`) only on tiny elements.

## Motion & Micro-interaction

Carousels with dot indicators are the main motion. Recommended: slide transitions under 400ms and `prefers-reduced-motion` support.

## Voice & Content Strategy

- **Tone:** confident and friendly Indonesian, with casual particles: `Gabung jadi GoTroops, yuk!`
- **Hashtag slogans:** `#PastiAdaJalan` (there's always a way).
- **CTAs:** short verbs: `Gabung` (join), `Selengkapnya` (see more).
- **Numbers:** the site writes `3 juta` and `6.4 juta`. Standard Indonesian uses a decimal comma (`6,4 juta`); pick one and stay consistent. For money use `Rp25.000`, as in [typography/id.md](../../typography/id.md).

## Components

### Buttons

- **Primary (`button-primary`):** #00880D fill, white 16px/600 label, fully round, 44px tall. Same on white and navy backgrounds.

### Service Card

`service-card-*`: 24px radius, about 350px tall, solid dark shade with a white 24px bold title in the top left, and an inner art panel in the lighter shade. One card per service line.

### Stat Block

`stat-number` (28px bold) above a one-line description in 16px body.

### Header

`header`: navy, 100px tall on desktop, white 18px semibold links, a green `Gabung` pill on the right.

### Carousel Dots

8px circles; the active dot is Gojek green (`carousel-dot-active`).

## Do's and Don'ts

- Do use #00880D for buttons and #00AA13 for accents.
- Do alternate navy and white sections.
- Do give each service line one color pair and keep it everywhere.
- Do write in friendly, direct Indonesian.
- Don't put small white text on the bright green.
- Don't mix service colors inside one card.
- Don't use Gojek's logo, fonts or illustrations.

## Responsive Behavior

### Breakpoints

Recommended: one column under 640px, two up to 1024px, three above.

### Touch Targets

Buttons are 44px tall. Keep links in dark sections at least 44px tall on touch screens.

### Collapsing Strategy

Service cards stack vertically on mobile. The header navigation collapses into a menu.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #00AA13
- Main text: `{colors.ink}` #000000
- Secondary text: `{colors.muted}` #696969
- Page or main surface: `{colors.canvas}` #FFFFFF
- Other roles: `{colors.primary-strong}` #00880D, `{colors.transport}` #008C15, `{colors.transport-light}` #00AA13, `{colors.food}` #AF272F, `{colors.food-light}` #EE2737
- Font: Plus Jakarta Sans; see Typography for the full stack and any free substitute.
- Corners: sm 2px, md 24px, lg 32px, xl 40px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML landing page for a fictional super app in Bahasa Indonesia: a header with a join button, a hero with a headline and download button, a "Layanan kami" section with two service cards (transport, food), carousel dots and two statistics. Use emoji for illustrations. Follow DESIGN.md."
- Desktop page: "Build a single mobile HTML landing page for a fictional super app in Bahasa Indonesia: a header with a join button, a hero with a headline and download button, a "Layanan kami" section with two service cards (transport, food), carousel dots and two statistics. Use emoji for illustrations. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Gojek's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-18 from computed styles on www.gojek.com/id-id/ (home page) at a 1024px viewport.
- The Gojek app was not measured. In-app screens such as ordering food or booking a ride are not described here; for that kind of screen see [Grab](../grab/DESIGN.md), which was measured from a food ordering site.

## Known Gaps

- No measurements from the app or from ordering flows.
- Spacing, page margins and breakpoints are recommendations.
- `{colors.divider-on-navy}` is a recommended value; dividers on navy were not measured.
