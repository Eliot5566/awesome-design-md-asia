# Vietnamese typography rules

Shared rules for any DESIGN.md in this repo that ships Vietnamese UI. A brand file can override a value, but it should say so.

## Language tag

- Set `lang="vi"`.

## Font coverage

- Vietnamese uses Latin letters with stacked diacritics (ấ, ặ, ỗ, ữ). A font must include the full Vietnamese set, or the browser will mix glyphs from a fallback font inside one word.
- Safe free choices: Be Vietnam Pro, Inter, Roboto, Noto Sans, Montserrat (check the subset includes `vietnamese` when loading from Google Fonts or Fontsource).
- Always load the `vietnamese` subset explicitly when self-hosting fonts.

## Line height and clipping

- Stacked marks sit high above capitals (Ấ, Ổ). Use at least 1.5 line height for body text and at least 1.25 for headings, and avoid fixed-height boxes with `overflow: hidden`.
- Be careful with all-caps labels: tight leading plus stacked marks collide with the line above.

## Line breaking

- Vietnamese words are single syllables separated by spaces, so ordinary line breaking works. Do not break inside a syllable.
- Strings are often noticeably longer than English. Test buttons and tabs with real copy.

## Numbers, money, dates

- Thousand separator is a dot, decimal separator a comma: `1.084.000`.
- Money: `1.084.000 ₫` or `1.084.000đ`, currency after the number.
- Dates: `16/12/2026` (day first). Time: `15:30`.

## Copy tone

- Consumer apps use polite but friendly address (`bạn`). Keep button labels to two or three words: `Tiếp tục`, `Đặt ngay`.
