---
version: alpha
name: KakaoTalk-design-analysis
description: Korea's messaging app and its built-in gift shop. White pages, near-black text, a dense two-to-four column product grid with 12px photo corners, and one famous yellow (#FEE500) reserved for the main action, with a near-black button beside it for the secondary one. Sale percentages are red, prices are bold black with the 원 unit in regular weight, and small labels are black chips with yellow text. Korean copy is friendly and short, with slight negative letter spacing almost everywhere.

colors:
  primary: "#FEE500"
  on-primary: "#111111"
  label-yellow: "#FFE700"
  secondary: "#191919"
  on-secondary: "#FFFFFF"
  ink: "#191919"
  body: "#333333"
  product-name: "#424242"
  sub: "#595959"
  muted: "#767676"
  sale: "#F6432F"
  accent-blue: "#0A73DC"
  biz-blue: "#3063D2"
  biz-tint: "#F5F7FD"
  border: "#E5E5E5"
  chip: "#F7F7F7"
  surface: "#F5F5F5"
  surface-soft: "#FAFAFA"
  tag-fill: "#F0F0F0"
  canvas: "#FFFFFF"
  rank-badge: "#424242"

typography:
  heading:
    fontFamily: "Pretendard, system-ui, -apple-system, 'Apple SD Gothic Neo', 'Noto Sans KR', sans-serif"
    fontSize: 26px
    fontWeight: 500
    lineHeight: 1.46
    letterSpacing: -0.02em
  section-tab:
    fontFamily: "Pretendard, system-ui, -apple-system, 'Apple SD Gothic Neo', 'Noto Sans KR', sans-serif"
    fontSize: 22px
    fontWeight: 700
    lineHeight: 1.5
  title:
    fontFamily: "Pretendard, system-ui, -apple-system, 'Apple SD Gothic Neo', 'Noto Sans KR', sans-serif"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.4
  body:
    fontFamily: "Pretendard, system-ui, -apple-system, 'Apple SD Gothic Neo', 'Noto Sans KR', sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.75
    letterSpacing: -0.04em
  price:
    fontFamily: "Pretendard, system-ui, -apple-system, 'Apple SD Gothic Neo', 'Noto Sans KR', sans-serif"
    fontSize: 15px
    fontWeight: 700
    lineHeight: 1.13
    letterSpacing: -0.03em
    fontFeature: "'tnum'"
  button:
    fontFamily: "Pretendard, system-ui, -apple-system, 'Apple SD Gothic Neo', 'Noto Sans KR', sans-serif"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.4
  product-name:
    fontFamily: "Pretendard, system-ui, -apple-system, 'Apple SD Gothic Neo', 'Noto Sans KR', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.29
    letterSpacing: -0.01em
  brand:
    fontFamily: "Pretendard, system-ui, -apple-system, 'Apple SD Gothic Neo', 'Noto Sans KR', sans-serif"
    fontSize: 13px
    fontWeight: 600
    lineHeight: 1.1
  meta:
    fontFamily: "Pretendard, system-ui, -apple-system, 'Apple SD Gothic Neo', 'Noto Sans KR', sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.42
    letterSpacing: -0.03em
  label:
    fontFamily: "Pretendard, system-ui, -apple-system, 'Apple SD Gothic Neo', 'Noto Sans KR', sans-serif"
    fontSize: 11px
    fontWeight: 500
    lineHeight: 1.82
    letterSpacing: -0.04em

rounded:
  xs: 4px
  sm: 6px
  md: 12px
  lg: 16px
  pill: 40px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 20px
  xxl: 24px
  section: 40px
  page-margin: 16px

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    height: 48px
  button-secondary:
    backgroundColor: "{colors.secondary}"
    textColor: "{colors.on-secondary}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    height: 48px
  button-outline:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    height: 46px
  button-login:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
  biz-link:
    backgroundColor: "{colors.biz-tint}"
    textColor: "{colors.biz-blue}"
    rounded: "{rounded.pill}"
    height: 40px
  page:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
  page-heading:
    textColor: "{colors.body}"
    typography: "{typography.heading}"
  section-tab-active:
    textColor: "{colors.accent-blue}"
    typography: "{typography.section-tab}"
  section-tab:
    textColor: "{colors.ink}"
    typography: "{typography.section-tab}"
  product-thumb:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.md}"
  product-brand:
    textColor: "{colors.ink}"
    typography: "{typography.brand}"
  product-name:
    textColor: "{colors.product-name}"
    typography: "{typography.product-name}"
  sale-percent:
    textColor: "{colors.sale}"
    typography: "{typography.price}"
  price:
    textColor: "{colors.ink}"
    typography: "{typography.price}"
  rank-badge:
    backgroundColor: "{colors.rank-badge}"
    textColor: "{colors.on-secondary}"
    rounded: "{rounded.xs}"
    size: 20px
  label-exclusive:
    backgroundColor: "{colors.secondary}"
    textColor: "{colors.label-yellow}"
    typography: "{typography.label}"
    rounded: "{rounded.xs}"
  tag-delivery:
    backgroundColor: "{colors.tag-fill}"
    textColor: "{colors.sub}"
    typography: "{typography.label}"
    rounded: "{rounded.xs}"
  chip:
    backgroundColor: "{colors.chip}"
    textColor: "{colors.ink}"
    rounded: "{rounded.lg}"
    height: 32px
  meta-text:
    textColor: "{colors.muted}"
    typography: "{typography.meta}"
  body-text:
    textColor: "{colors.body}"
    typography: "{typography.body}"
  divider:
    backgroundColor: "{colors.border}"
  card-title:
    textColor: "{colors.ink}"
    typography: "{typography.title}"
  surface-soft-band:
    backgroundColor: "{colors.surface-soft}"
---

# KakaoTalk-inspired design analysis

> Unofficial design analysis written from Kakao's public websites: the KakaoTalk gift shop (gift.kakao.com) and the Kakao Login design guide on Kakao Developers. Not affiliated with, endorsed by, or provided by Kakao Corp. No logos, speech-bubble symbol, Kakao Friends characters, emoticons or brand fonts are included. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

KakaoTalk is on almost every phone in Korea, and its yellow is one of the most recognized colors in Korean UI. The gift shop inside the app, which also runs on the web, shows how Kakao uses that yellow in a commerce setting:

- **Yellow means "do the main thing".** The gift button (`선물하기`) is yellow with near-black text. Next to it, the second action (`나에게 선물`, gift to myself) is near-black with white text. Nothing else on the page is filled yellow.
- **White, dense, photo-led.** Products sit in a tight grid of square photos with 12px corners, and the text block under each photo is small and packed: brand, name, sale percent, price, a delivery tag and a wish count.
- **Black chips with yellow text** mark labels such as `단독` (exclusive), so the yellow still shows up on a busy grid without becoming a background color.
- **Red only for discounts.** The sale percentage is the only red on the card.
- **Tight Korean type.** Almost every text style has slight negative letter spacing.

Use this file for Korean shopping, gifting and messaging-adjacent screens that should feel like Kakao.

## Colors

### Brand & Accent

- **Kakao Yellow (`{colors.primary}`, #FEE500):** the main action. Measured on the gift button, and the published Kakao Login guide fixes the same value for the login button container. Text on it is `{colors.on-primary}` (#111111); the login guide asks for black at 85% opacity.
- **Label yellow (`{colors.label-yellow}`, #FFE700):** yellow text on black label chips. A slightly different yellow (#FFEB00) also appears as a fill on one small promo label; treat both as the same family and default to #FEE500 for fills.
- **Near-black (`{colors.secondary}`, #191919):** the second filled button and label chips.
- **Blue (`{colors.accent-blue}`, #0A73DC):** the selected tab in ranking sections and small highlighted words. Not used for buttons.
- **Business blue (`{colors.biz-blue}`, #3063D2):** only the "gifts for business" link, as text on a 5% tint of itself.

### Surface

- **Canvas (`{colors.canvas}`):** every page.
- **Chip (`{colors.chip}`, #F7F7F7):** rounded summary chips on product pages.
- **Surface (`{colors.surface}`, #F5F5F5) and soft (`{colors.surface-soft}`, #FAFAFA):** photo placeholders and quiet bands.
- **Tag fill (`{colors.tag-fill}`):** the 6% black fill behind small tags such as `무료배송` (free delivery), shown here as the flat equivalent on white.
- **Border (`{colors.border}`, #E5E5E5):** 1px dividers.

### Text

- **Ink (`{colors.ink}`, #191919):** prices, brand names, headings.
- **Body (`{colors.body}`, #333333):** paragraphs and the large page question.
- **Product name (`{colors.product-name}`, #424242):** two-line product titles, a step lighter than prices.
- **Sub (`{colors.sub}`, #595959):** tag text.
- **Muted (`{colors.muted}`, #767676):** wish counts and other meta.

### Semantic

- **Sale (`{colors.sale}`, #F6432F):** discount percentages only. White on this red is 3.6:1, so do not use it as a fill behind small text.

### Contrast note

#111111 on #FEE500 is about 14.8:1, so the yellow button is very readable. The problem is the other direction: yellow text on white is unreadable. Yellow is only ever a fill, or text on black.

## Typography

### Font Family

- The gift shop serves a Kakao web font, followed by `system-ui` and Apple SD Gothic Neo. Kakao's corporate site uses its own KakaoSmall and KakaoBig faces. None of these are free to ship.
- Use **Pretendard** (SIL OFL) as the substitute. It sits close to the system fonts the stack falls back to.

### Hierarchy

| Token | Size | Weight | Tracking | Use |
| --- | --- | --- | --- | --- |
| `{typography.heading}` | 26px | 500 | -0.02em | Page question ("선물할 친구를 선택해 주세요.") |
| `{typography.section-tab}` | 22px | 700 | 0 | Ranking section tabs |
| `{typography.title}` | 18px | 600 | 0 | Card and section titles |
| `{typography.body}` | 16px | 400 | -0.04em | Paragraphs, 1.75 line height |
| `{typography.price}` | 15px | 700 | -0.03em | Price numbers and sale percent |
| `{typography.button}` | 15px | 400 | 0 | Button labels |
| `{typography.product-name}` | 14px | 400 | -0.01em | Product names, two lines max |
| `{typography.brand}` | 13px | 600 | 0 | Brand above the product name |
| `{typography.meta}` | 12px | 400 | -0.03em | Wish counts, small meta |
| `{typography.label}` | 11px | 500 | -0.04em | Tags and label chips |

Measured letter spacing is in pixels (for example -0.45px on 15px prices and -0.608px on 16px body); the em values above are rounded from those.

### Principles

- The number and the unit are set separately: `36,900` in 700 and `원` in 400 at the same size. The sale percent follows the same rule: `22` bold, `%` regular, both red.
- Button labels are regular weight (400), not bold. The yellow carries the emphasis.
- Product names stay at 14px and clamp to two lines.

### CJK Font Stacks

- Korean (primary market): Pretendard, then Apple SD Gothic Neo and Noto Sans KR. Always `word-break: keep-all`. Follow [typography/ko.md](../../typography/ko.md).
- If you localize into Japanese or Traditional Chinese, drop the negative tracking to 0 and raise line height on body text to 1.7. Follow [typography/ja.md](../../typography/ja.md) or [typography/zh-tw.md](../../typography/zh-tw.md).

### Line Breaking & Punctuation

- `word-break: keep-all` so Korean words never split mid-word.
- Western punctuation. Product names often start with a bracketed tag such as `[단독]`; keep the brackets half-width.

### Note on Font Substitutes

Replace Kakao's fonts with Pretendard. Do not draw the speech-bubble symbol, and do not use Kakao Friends characters or emoticons; use your own icons or plain emoji.

## Layout

### Spacing System

4px base. Recommended: 12 to 20px gutters in product grids, 8px between the photo and the text block, and about 40px between sections. These were not measured.

### Grid & Container

- **Mobile:** two-column product grid, 16px side margins (recommended). Ranking lists can switch to a single column with a small photo on the left.
- **Desktop web:** the measured gift shop uses a centered 1280px container with product cards 190px wide, five or six per row.
- **Product page:** photo on top or left, a summary block with chips, and the two filled buttons (`나에게 선물` and `선물하기`) side by side, each 48px tall and the same width.

### Desktop Layout

Measured on gift.kakao.com at a 1024px viewport (the site uses a centered 1280px-wide header):

- **Header:** wordmark, then 홈, 위시, 선물함, 카테고리 links, and 로그인 on the right. The business link pill (`biz-link`) was measured on product pages; placing it in the header, as the preview does, is a recommendation.
- **Page question:** a large 26px/500 line such as `선물할 친구를 선택해 주세요.`
- **Ranking:** 22px bold section tabs with the active one in blue, a price-band filter row, then product cards 190px wide with 12px photo corners, several per row.
- **Product page:** the two filled buttons (`나에게 선물` and `선물하기`) side by side, 48px tall, each about 123px wide in the purchase box.

See [preview/desktop.html](preview/desktop.html). The six-column grid at 1280px in the preview is a recommendation.

### Whitespace Philosophy

Inside a product card there is almost no whitespace; between sections there is plenty. Keep cards dense and let section spacing do the separating.

## Elevation & Depth

Flat. Product cards have no border or shadow; the photo corner radius defines the card. The only measured shadows are very faint, for example `0 2px 8px rgba(0, 0, 0, 0.03)` on a floating bar.

## Shapes

- 4px (`{rounded.xs}`) on tags, label chips and the rank badge.
- 6px (`{rounded.sm}`) on buttons.
- 12px (`{rounded.md}`) on product photos, and on the Kakao Login button (from the published guide).
- 16px (`{rounded.lg}`) on summary chips.
- Pills (`{rounded.pill}`, `{rounded.full}`) on header links and filters.

## Motion & Micro-interaction

Not measured. Recommended: quick fades for wish (heart) toggles, a short scale on the heart, and no motion on prices. Honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Tone:** warm and casual, 해요체: `선물할 친구를 선택해 주세요.`, `형제/자매 선물로도 괜찮아요`.
- **Gifting language:** the product is framed around the person receiving it: occasions (`축하해요`, `고마워요`), recipients and price bands (`1만원 미만`, `1만원대`, `2만원대`).
- **Money:** `36,900원`, unit after the number, no space. Price-band filters use 만원.
- **Counts:** wish counts are plain numbers next to a heart.

## Components

### Buttons

- **Primary (`button-primary`):** yellow fill, #111111 label, 15px regular, 6px radius, 48px tall. Measured on `선물하기`.
- **Secondary (`button-secondary`):** #191919 fill, white label, same size. Measured on `나에게 선물`.
- **Outline (`button-outline`):** white with a 1px gray border, 46px tall, for add-to-cart.
- **Login (`button-login`):** if you show a "Login with Kakao" button, follow Kakao's own guide: #FEE500 container, black symbol, black 85% label, 12px radius, and Kakao's official symbol, which this repository does not include.

### Product Card

Square photo with 12px corners (`product-thumb`), optional rank badge in the top left (`rank-badge`, 20px, #424242, white 12px bold), label chips below the photo (`label-exclusive`), then brand (`product-brand`), two-line name (`product-name`), sale percent and price on one line, a gray delivery tag (`tag-delivery`), and a row with cart and heart icons plus the wish count (`meta-text`).

### Section Tabs

Large 22px bold text tabs (`section-tab`); the active tab turns blue (`section-tab-active`). No underline pill.

### Chips

`chip`: #F7F7F7 fill, 16px radius, 32px tall, 14px text. Used for short AI review summaries on product pages.

### Price-band Filter

A horizontal row of text filters (`1만원 미만`, `1만원대`, ...). Recommended style: 14px text, selected item in ink with bold weight.

## Do's and Don'ts

- Do keep yellow for one filled action per screen.
- Do pair the yellow button with a near-black one when there are two actions.
- Do set prices bold and units regular.
- Do use black chips with yellow text for small labels.
- Don't use yellow as text on white or as a page background.
- Don't use red for anything but discounts.
- Don't use Kakao's speech-bubble symbol, Kakao Friends or Kakao fonts.

## Responsive Behavior

### Breakpoints

Recommended: two columns under 600px, three or four up to 1024px, five or six at the 1280px container.

### Touch Targets

Primary buttons are 48px tall. Icon buttons in cards (cart, heart) should get at least 44px of hit area even though the icons are about 18px.

### Collapsing Strategy

Side-by-side buttons stay side by side on phones, each taking half the width. Section tabs scroll horizontally.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #FEE500
- Main text: `{colors.ink}` #191919
- Secondary text: `{colors.sub}` #595959
- Page or main surface: `{colors.canvas}` #FFFFFF
- Other roles: `{colors.label-yellow}` #FFE700, `{colors.secondary}` #191919, `{colors.body}` #333333, `{colors.product-name}` #424242, `{colors.muted}` #767676
- Font: Pretendard; see Typography for the full stack and any free substitute.
- Corners: xs 4px, sm 6px, md 12px, lg 16px, pill 40px, full 9999px

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional gift shop inside a messaging app: a question asking what to send to a friend, ranking tabs, price-band filters, a two-column grid of four ranked gifts with labels, sale percent, price in won, delivery tag and wish count, and two buttons at the bottom ("gift to myself" and "send a gift"). Use emoji for product photos. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional gift shop inside a messaging app: a question asking what to send to a friend, ranking tabs, price-band filters, a two-column grid of four ranked gifts with labels, sale percent, price in won, delivery tag and wish count, and two buttons at the bottom ("gift to myself" and "send a gift"). Use emoji for product photos. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out KakaoTalk's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-18 from computed styles on gift.kakao.com (home ranking section and a product page) at a 1024px viewport.
- Kakao Login button colors, label opacity and 12px radius are from the Kakao Login design guide on developers.kakao.com.
- Kakao's corporate site (kakaocorp.com) was checked for fonts only; it uses a black, white and gray palette without the yellow.
- The KakaoTalk app itself was not measured.

## Known Gaps

- No measurements from the native app (chat list, chat room, profile). Chat bubble and chat background colors are deliberately not given, because they were not measured.
- Mobile web breakpoints, grid gutters and page margins are recommendations.
- Dark mode was not measured.
