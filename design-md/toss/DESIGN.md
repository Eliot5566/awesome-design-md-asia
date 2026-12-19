---
version: alpha
name: Toss-design-analysis
description: Korea's consumer finance super app, reduced to essentials. White and very light gray surfaces, near-black text set in large, heavy weights with slight negative tracking, and one clear blue (#3182F6) for the single action on each screen. Money amounts are the largest element on the page. Cards and sheets use generous 16px-plus corners and almost no shadow, primary buttons are wide and tall, and copy is written in the friendly 해요체 register. The whole system follows the company's published "One Thing" principle, one core message per page.

colors:
  primary: "#3182F6"
  primary-pressed: "#2272EB"
  primary-strong: "#1B59C5"
  primary-tint: "#EBF4FF"
  on-primary: "#FFFFFF"
  ink: "#1E1F21"
  body: "#36383A"
  sub: "#525355"
  muted: "#757779"
  placeholder: "#939597"
  disabled: "#BBBDBF"
  border: "#D7D9DB"
  hairline: "#E9EBED"
  surface: "#F2F4F6"
  surface-soft: "#F6F7F9"
  canvas: "#FFFFFF"
  danger: "#EF3341"
  danger-tint: "#FFEFEF"
  success: "#00B67C"
  success-strong: "#1F9D6F"
  dim: "rgba(0, 0, 0, 0.2)"
  dark:
    canvas: "#171719"
    surface: "#202022"
    surface-raised: "#2B2B2D"
    on-surface: "#FFFFFF"

typography:
  display:
    fontFamily: "'Toss Product Sans', Pretendard, -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', 'Noto Sans KR', sans-serif"
    fontSize: 36px
    fontWeight: 700
    lineHeight: 1.28
    letterSpacing: -0.02em
  amount:
    fontFamily: "'Toss Product Sans', Pretendard, -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', 'Noto Sans KR', sans-serif"
    fontSize: 30px
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: -0.02em
    fontFeature: "'tnum'"
  headline-lg:
    fontFamily: "'Toss Product Sans', Pretendard, -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', 'Noto Sans KR', sans-serif"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.4
    letterSpacing: -0.02em
  headline-md:
    fontFamily: "'Toss Product Sans', Pretendard, -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', 'Noto Sans KR', sans-serif"
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.48
    letterSpacing: -0.02em
  title:
    fontFamily: "'Toss Product Sans', Pretendard, -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', 'Noto Sans KR', sans-serif"
    fontSize: 17px
    fontWeight: 700
    lineHeight: 1.48
    letterSpacing: -0.02em
  button:
    fontFamily: "'Toss Product Sans', Pretendard, -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', 'Noto Sans KR', sans-serif"
    fontSize: 17px
    fontWeight: 600
    lineHeight: 1.5
  body-lg:
    fontFamily: "'Toss Product Sans', Pretendard, -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', 'Noto Sans KR', sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: -0.02em
  body-md:
    fontFamily: "'Toss Product Sans', Pretendard, -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', 'Noto Sans KR', sans-serif"
    fontSize: 15px
    fontWeight: 500
    lineHeight: 1.6
  label:
    fontFamily: "'Toss Product Sans', Pretendard, -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', 'Noto Sans KR', sans-serif"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.6
    letterSpacing: -0.02em
  caption:
    fontFamily: "'Toss Product Sans', Pretendard, -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', 'Noto Sans KR', sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.4

rounded:
  sm: 8px
  md: 12px
  lg: 16px
  xl: 22px
  xxl: 32px
  full: 9999px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 20px
  xxl: 24px
  section: 32px
  page-margin: 24px

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.lg}"
    height: 56px
  button-primary-pressed:
    backgroundColor: "{colors.primary-pressed}"
  button-pill:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    height: 48px
  button-secondary:
    backgroundColor: "{colors.primary-tint}"
    textColor: "{colors.primary-strong}"
    typography: "{typography.button}"
    rounded: "{rounded.lg}"
    height: 56px
  button-neutral:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.body}"
    typography: "{typography.button}"
    rounded: "{rounded.lg}"
    height: 56px
  button-disabled:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.disabled}"
  page:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
  page-grouped:
    backgroundColor: "{colors.surface}"
  card:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xl}"
    padding: 24px
  card-flat:
    backgroundColor: "{colors.surface-soft}"
    rounded: "{rounded.lg}"
    padding: 20px
  page-title:
    textColor: "{colors.ink}"
    typography: "{typography.headline-lg}"
  amount-display:
    textColor: "{colors.ink}"
    typography: "{typography.amount}"
  list-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.body-md}"
    height: 64px
  list-row-sub:
    textColor: "{colors.muted}"
    typography: "{typography.caption}"
  input-field:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.title}"
  input-placeholder:
    textColor: "{colors.placeholder}"
  helper-text:
    textColor: "{colors.sub}"
    typography: "{typography.caption}"
  danger-text:
    textColor: "{colors.danger}"
  error-banner:
    backgroundColor: "{colors.danger-tint}"
    textColor: "{colors.danger}"
    rounded: "{rounded.md}"
  success-text:
    textColor: "{colors.success-strong}"
  badge-success:
    textColor: "{colors.success}"
    typography: "{typography.label}"
  bottom-sheet:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xxl}"
  dim-overlay:
    backgroundColor: "{colors.dim}"
  hero-title:
    textColor: "{colors.ink}"
    typography: "{typography.display}"
  dark-page:
    backgroundColor: "{colors.dark.canvas}"
    textColor: "{colors.dark.on-surface}"
  dark-card:
    backgroundColor: "{colors.dark.surface}"
    textColor: "{colors.dark.on-surface}"
  dark-card-raised:
    backgroundColor: "{colors.dark.surface-raised}"
---

# Toss-inspired design analysis

> Unofficial design analysis written from Toss's public websites (toss.im and the Toss Payments developer center). Not affiliated with, endorsed by, or provided by Viva Republica. No logos, 3D illustrations, emoji fonts or other brand assets are included. The Toss Design System Figma kit is licensed only for Apps in Toss development; it was not used as a source. See [DISCLAIMER.md](../../DISCLAIMER.md).

## Overview

Toss's simple finance UI has become a reference point for Korean product design. The look comes from a few strict habits:

- **One thing per screen.** Toss's published product principles ask that each page deliver one clear core message. Visually that means one heading, one big number or input, and one primary button.
- **Type does the work.** Headings are large and bold with tight negative tracking; amounts are the largest text on screen. Color is almost absent.
- **One blue.** Toss Blue (`{colors.primary}`, #3182F6) marks the primary action and selected states. Red and green are reserved for errors and success.
- **Soft, flat surfaces.** White pages, very light gray groupings (#F2F4F6), large corner radii and almost no shadow.
- **Plain, warm Korean.** Copy uses the polite but casual 해요체 and explains why an action is needed before asking for it.

Use this file for fintech, payments, onboarding and form flows that should feel like Toss.

## Colors

### Brand & Accent

- **Toss Blue (`{colors.primary}`, #3182F6):** primary buttons, links, selected tabs and checkboxes. Pressed: `{colors.primary-pressed}` (#2272EB).
- **Blue tint (`{colors.primary-tint}`) with `{colors.primary-strong}` text:** secondary buttons next to a primary one.

### Surface

- **Canvas (`{colors.canvas}`):** the default page.
- **Surface (`{colors.surface}`, #F2F4F6):** grouped pages where white cards sit on gray, neutral buttons, disabled buttons.
- **Surface soft (`{colors.surface-soft}`, #F6F7F9):** flat inset cards on a white page.

### Text

A ten-step neutral gray scale. In practice four levels carry the UI:

- **Ink (`{colors.ink}`, #1E1F21):** headings and amounts.
- **Body (`{colors.body}`, #36383A):** default text.
- **Muted (`{colors.muted}`, #757779):** secondary lines in lists, timestamps.
- **Placeholder (`{colors.placeholder}`) and Disabled (`{colors.disabled}`).**

The marketing site at toss.im uses a slightly blue-tinted version of the same scale (for example #1C1F25 for headings and #727780 for secondary text). Either works; do not mix both on one screen.

### Semantic

- **Danger (`{colors.danger}`, #EF3341):** errors and destructive actions. `{colors.danger-tint}` for error banners.
- **Success (`{colors.success}`, #00B67C):** completed states. Use the darker `{colors.success-strong}` for text on white.

### Dark mode

The developer center ships a dark theme: canvas `{colors.dark.canvas}` (#171719), surfaces at `{colors.dark.surface}` (#202022) and `{colors.dark.surface-raised}` (#2B2B2D), and the top of the gray scale flips to white. Blue stays #3182F6 in both themes.

### Contrast note

White on #3182F6 measures about 3.7:1, enough for the large 17px/600 button labels Toss uses (WCAG AA large text) but not for small text. Do not put 13 to 14px regular text on the blue.

## Typography

### Font Family

- **Toss Product Sans** is Toss's own typeface and is not free for third-party use. Do not ship it.
- **Pretendard** (SIL OFL) is the substitute. It is metrically close to the Apple system font, is common in Korean product teams, and covers Hangul and Latin.

### Hierarchy

| Token | Size | Weight | Tracking | Use |
| --- | --- | --- | --- | --- |
| `{typography.display}` | 36px | 700 | -0.02em | Marketing heroes |
| `{typography.amount}` | 30px | 700 | -0.02em | Balances and transfer amounts, tabular figures |
| `{typography.headline-lg}` | 24px | 700 | -0.02em | Page question or title ("얼마를 보낼까요?") |
| `{typography.headline-md}` | 18px | 700 | -0.02em | Section and card titles |
| `{typography.title}` | 17px | 700 | -0.02em | List titles, input values |
| `{typography.button}` | 17px | 600 | 0 | Primary buttons |
| `{typography.body-lg}` | 16px | 400 | -0.02em | Paragraphs |
| `{typography.body-md}` | 15px | 500 | 0 | List rows |
| `{typography.label}` | 14px | 600 | -0.02em | Small labels, chips |
| `{typography.caption}` | 13px | 400 | 0 | Helper and meta text |

### Principles

- Headings are written as questions or short statements and set big: the page title is often the only text above the input.
- Use tabular figures (`font-feature-settings: "tnum"`) on amounts so digits do not jump while typing.
- Two or three weights per screen at most: 700 for the title and amount, 600 for buttons, 400 or 500 for everything else.

### CJK Font Stacks

- Korean (primary market): Pretendard first, then system Korean faces. Always `word-break: keep-all`. Negative tracking as in the tokens. Follow [typography/ko.md](../../typography/ko.md).
- If you localize into Japanese or Traditional Chinese, drop the negative tracking to 0 and raise body line height to 1.7. Follow [typography/ja.md](../../typography/ja.md) or [typography/zh-tw.md](../../typography/zh-tw.md).

### Line Breaking & Punctuation

- `word-break: keep-all` keeps Korean words intact; headings should still be written short enough to fit two lines on a 360px screen.
- Western punctuation only.

### Note on Font Substitutes

Replace Toss Product Sans with Pretendard. Do not use Tossface (Toss's emoji font) either; use system emoji or your own icons.

## Layout

### Spacing System

4px base, with 8, 12, 16, 20 and 24px as the common steps. Use a 24px side margin on mobile (recommended), a little wider than most apps, to give the single focus room. Sections are separated by 32px or by a full-width band of `{colors.surface}`.

### Grid & Container

- **Mobile flows:** a single column. Title at the top, content in the middle, a full-width primary button pinned at the bottom of the screen above the safe area.
- **Grouped home screens:** white cards (`card`, 22px radius) stacked on the gray surface, each card one topic: an account, a spending summary, a recommendation.
- **Desktop marketing pages:** centered single column with very large type and wide margins.

### Desktop Layout

Measured at 1280px on the toss.im marketing site:

- **Header:** 64px, white. Logo on the left, five centered links (서비스, 비즈니스, 회사소개, 뉴스룸, 채용) at 16px/500 in #333840, and on the right a language switch and an `앱 다운로드` button on a 5% navy tint (`rgba(7, 25, 76, 0.05)`), 12px radius, 36px tall.
- **Hero:** a full-width photo panel inset 16px from the window edges, about 712px tall, with 40px corners. The headline sits over the photo at 60px/700 with a 72px line height, in white.
- **Feature sections:** two-line statements at 40px/700 (56px line height) in a text column starting about 200px from the left, beside a phone mockup. The page is very long and scroll-animated.
- The marketing site uses the blue-tinted grays (#1C1F25 headings, #727780 secondary text) mentioned under Colors.

See [preview/desktop.html](preview/desktop.html).

### Whitespace Philosophy

Whitespace is the main structural tool. A screen has one focus and a lot of empty space around it; never fill space with secondary content just because it is available.

## Elevation & Depth

Close to flat. Depth comes from the gray surface under white cards. Where a shadow appears, it is large and very faint, for example `0 5px 24px rgba(2, 32, 71, 0.05)`. Bottom sheets sit over a light dim (`{colors.dim}`), not a dark one.

## Shapes

- 16px (`{rounded.lg}`) for buttons and flat cards.
- 22px (`{rounded.xl}`) for cards on grouped screens.
- 32px (`{rounded.xxl}`) for bottom sheets and large marketing panels.
- Pills (`{rounded.full}`) for floating call-to-action buttons and chips on marketing pages.
- Avatars and bank icons are circles.

## Motion & Micro-interaction

Toss's published principles include "No More Loading", so motion should make the product feel instant rather than decorated. Recommended (not measured): keep transitions under 300ms, use deceleration curves for entering screens and sheets, give pressed buttons immediate feedback, and honor `prefers-reduced-motion`.

## Voice & Content Strategy

- **Tone:** friendly, polite 해요체: `송금했어요`, `계좌를 연결해 주세요`. Avoid stiff 합니다체 and finance jargon.
- **Titles as questions:** `어디로 보낼까요?`, `얼마를 보낼까요?`.
- **Explain why:** before asking for sensitive input, one short line says why it is needed.
- **Buttons:** short outcome verbs: `다음`, `확인`, `보내기`.
- **Money:** `1,084원`, unit after the number; large amounts with 만: `3만 원`.

## Components

### Buttons

- **Primary (`button-primary`):** full-width, 56px tall, 16px radius, blue fill, white 17px/600 label, pinned to the bottom of the screen in flows. The 17px/600 label is measured from the web; the height is recommended.
- **Pill (`button-pill`):** 48px tall fully rounded blue button for floating calls to action on marketing pages.
- **Secondary (`button-secondary`):** light blue fill with darker blue label, placed beside or above the primary.
- **Neutral (`button-neutral`):** gray fill, dark label, for "cancel" or "later".
- **Disabled (`button-disabled`):** gray fill with light gray label; the primary button stays visible but disabled until input is valid.

### Amount Input

A large `amount-display` number with the unit (원) after it, an underline or no border at all, the account and balance in `helper-text` below, and a numeric keypad. The primary button sits above the keypad.

### List Row

`list-row`: 64px tall. Circular icon or bank logo on the left, title in `body-md` with a muted sub line, value or chevron on the right. No dividers between rows inside a card.

### Card

`card`: white, 22px radius, 24px padding, on the gray page. Title in `headline-md`, content, and at most one text-button action.

### Bottom Sheet

`bottom-sheet`: white, 32px top corners, a title, a short explanation, and one or two buttons stacked or side by side.

### Error Banner

`error-banner`: red tint with red text, 12px radius, under the field it refers to.

## Do's and Don'ts

- Do keep one primary action per screen.
- Do make the amount or the question the biggest element.
- Do use gray surfaces and white cards instead of borders and shadows.
- Do write in 해요체 and explain why before asking.
- Don't use blue for decoration; it always means "tap to continue".
- Don't put two primary buttons side by side.
- Don't use Toss Product Sans, Tossface or Toss's 3D illustration style.

## Responsive Behavior

### Breakpoints

Product flows are designed for phones first. On wider screens keep the single column at a phone-like width (about 480px) and center it rather than stretching.

### Touch Targets

Primary buttons are 56px tall, list rows 64px. Nothing interactive below 44px.

### Collapsing Strategy

Marketing pages collapse multi-column feature rows into a single column of large statements, keeping the type scale large.

## Agent Prompt Guide

### Quick Reference

- Primary color: `{colors.primary}` #3182F6
- Main text: `{colors.ink}` #1E1F21
- Secondary text: `{colors.sub}` #525355
- Page or main surface: `{colors.canvas}` #FFFFFF
- Other roles: `{colors.primary-pressed}` #2272EB, `{colors.primary-strong}` #1B59C5, `{colors.primary-tint}` #EBF4FF, `{colors.body}` #36383A, `{colors.muted}` #757779
- Font: Toss Product Sans; see Typography for the full stack and any free substitute.
- Corners: sm 8px, md 12px, lg 16px, xl 22px, xxl 32px, full 9999px
- Dark mode (measured): `{colors.dark.canvas}` #171719, `{colors.dark.surface}` #202022, `{colors.dark.surface-raised}` #2B2B2D, `{colors.dark.on-surface}` #FFFFFF

### Example Prompts

- Phone screen: "Build a single mobile HTML page for a fictional payments app. Show the step of a bank transfer where the user enters the amount to send to 김하늘, with a numeric keypad. Follow DESIGN.md."
- Desktop page: "Build a single desktop web page, 1280px wide, for a fictional payments app. Show the step of a bank transfer where the user enters the amount to send to 김하늘, with a numeric keypad. Follow DESIGN.md, including the Desktop Layout section."
- Restyle existing code: "Restyle the screens in src/ to follow DESIGN.md. Keep the layout and copy; change colors, type, spacing, corners and shadows to the tokens, and set the language rules from the Typography section."

### Iteration Tips

- When a detail is off, name the section to check, for example "recheck Typography > CJK Font Stacks" or "use the components listed under Components".
- Build the phone screen at 390px first, then ask for the desktop page from Layout > Desktop Layout.
- Keep the product, people and prices fictional and leave out Toss's logo and artwork, as the note at the top of this file says.

## Sources & Measurement

- Measured on 2026-12-16 from computed styles on toss.im (mobile viewport) and from the CSS custom properties served by the Toss Payments developer center (developers.tosspayments.com), which uses the Toss Design System base palette.
- The "One Thing" principle is from Toss's published product principles (toss.im/tossfeed/article/tossproductprinciples).
- The Toss mobile app was not measured. Component sizes for app-only patterns (amount input, list rows, bottom sheets) follow the measured web values and Toss's public principles, not app screenshots.
- Desktop layout measured on 2026-12-18 from toss.im at a 1280px viewport.

## Known Gaps

- No measured values from the native app.
- Exact app motion curves are not public.
- The amount size (30px), list row height (64px), primary button height (56px) and page margin are recommended values for app-style screens, chosen to match the measured web scale. They were not measured from the app.
