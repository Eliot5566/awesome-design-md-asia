# Japanese typography rules

Shared rules for any DESIGN.md in this repo that ships Japanese UI. A brand file can override a value, but it should say so.

## Language tag

- Set `lang="ja"` on the page. Pan-CJK fonts such as Noto Sans CJK use the tag to pick Japanese glyph forms, and line-breaking rules (kinsoku) depend on it.

## Font stack

```css
font-family: "Hiragino Sans", "Hiragino Kaku Gothic ProN", "Noto Sans JP", "Yu Gothic", Meiryo, sans-serif;
```

- Hiragino is the iOS and macOS system font, Yu Gothic and Meiryo the Windows ones, Noto Sans JP the free fallback (SIL OFL).
- Yu Gothic on Windows renders thin at weight 400. If you list it, either set `font-weight: 500` for body text or put Meiryo or Noto Sans JP before it.
- Many Japanese sites put a Latin face first (`"Helvetica Neue", Arial, ...`) so digits and Latin letters use it, then fall through to the Japanese face.

## Size, weight and line height

| Use | Size | Weight | Line height |
| --- | --- | --- | --- |
| Body | 14 to 16px | 400 | 1.6 to 1.8 |
| Dense list text | 12 to 14px | 400 | 1.4 to 1.5 |
| Headings | 18 to 28px | 600 to 700 | 1.3 to 1.5 |
| Minimum | 10px (badges), 12px (text) | | |

- Japanese product UI is denser than Western UI and commonly uses 12 to 14px. That is fine as long as line height stays generous.

## Letter spacing and proportional kana

- Body text: `0` to `0.04em`.
- Headings and short labels can use proportional metrics, `font-feature-settings: "palt";`, which tightens kana and punctuation. Do not use `palt` for long body text.

## Line breaking

- Use `line-break: strict;` so small kana (ゃ, ッ) and closing punctuation do not start a line.
- For headings, `word-break: auto-phrase;` (supported in recent Chromium with `lang="ja"`) breaks at phrase boundaries instead of mid-word. Otherwise insert `<wbr>` or manual breaks in short headings.

## Punctuation and characters

- Use 、 and 。 for commas and periods. Some technical products use ，and ．, but consumer apps use 、。.
- Quotes: 「」, nested 『』.
- Use full-width katakana only. Never half-width katakana (ｶﾀｶﾅ).
- Use half-width digits and Latin letters.
- Long vowel mark is ー, not a hyphen or dash.

## Mixing Japanese with Latin and numbers

- Japanese UI usually does not insert spaces between kana or kanji and Latin letters or digits. Some products add a thin gap; where supported, `text-autospace: normal;` does this in CSS.
- Units follow the number without a space in most consumer UI: `3件`, `500円`.

## Emphasis

- Do not use italics. Emphasize with weight, color, or a marker-style background highlight, which is common in Japanese commerce.

## Numbers, money, dates

- Money: `¥1,084` in commerce UI, `1,084円` in running text. Tax notes are common: `(税込)`.
- Dates: `2026年12月16日(水)` or `2026/12/16`.
- Time: `15:30`, 24-hour, is the norm in apps.

## Copy tone

- Consumer apps use polite です・ます form for sentences and plain noun or verb forms for buttons: `購入手続きへ`, `いいね!`, `出品する`.
- Keep button labels short. Japanese strings are often longer than English ones at the same meaning, so test layouts with real copy.
