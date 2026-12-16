# Traditional Chinese (Taiwan) typography rules

Shared rules for any DESIGN.md in this repo that ships Traditional Chinese UI. A brand file can override a value, but it should say so.

## Language tag

- Set `lang="zh-Hant-TW"` on the page (or `zh-TW`). Pan-CJK fonts such as Noto Sans CJK pick their glyph variants from this tag. With a wrong tag you get Simplified-style or Japanese-style forms for the same code point.
- Never mix Simplified characters into Traditional copy. Watch for 里/裡, 后/後, 台/臺 (both 台 and 臺 are fine in Taiwan; pick one and keep it).

## Font stack

```css
font-family: "PingFang TC", "Noto Sans TC", "Microsoft JhengHei", "Heiti TC", sans-serif;
```

- PingFang TC is the iOS and macOS system font, Microsoft JhengHei the Windows one, Noto Sans TC the free fallback on Android, Linux and the web (SIL OFL).
- Put the Latin brand face first only if it has no CJK glyphs and you want Latin text in that face. The browser falls through to the CJK face per character.
- Do not use a Simplified Chinese font (PingFang SC, Microsoft YaHei) as the fallback. Taiwanese readers notice the different glyph shapes immediately.

## Size, weight and line height

| Use | Size | Weight | Line height |
| --- | --- | --- | --- |
| Body | 15 to 16px | 400 | 1.6 to 1.75 |
| Dense list text | 13 to 14px | 400 | 1.5 |
| Headings | 20 to 28px | 600 to 700 | 1.3 to 1.4 |
| Minimum | 12px | | |

- Han characters are visually larger and denser than Latin at the same font size. Use more line height than a Latin-only design, never less than 1.5 for body text.
- Bold Han glyphs fill in quickly. Prefer 500 to 600 over 800 to 900 for anything under 20px.

## Letter spacing

- Keep body text at `0` or a small positive value (`0.02em` to `0.05em`). Negative tracking, common in Latin and Korean UI, makes Han characters collide.
- Headings can stay at `0`.

## Punctuation

- Use full-width punctuation: ，。、；：？！「」『』（）.
- Primary quotes are 「」, nested quotes 『』. Do not use curly quotes "" in Taiwanese UI copy.
- Ellipsis is two ellipsis characters (……); a dash is two em dashes (——).
- In Taiwan, the comma and period sit centered in the character box (Ministry of Education punctuation standard). Noto Sans TC and PingFang TC do this when the language tag is right; Simplified-style fonts place them bottom-left.
- Avoid putting closing punctuation at the start of a line. Use `line-break: strict;`.

## Mixing Han text with Latin and numbers

- Taiwanese tech and product copy commonly puts a space between Han characters and Latin letters or digits: `使用 LINE 傳送`, `共 3 件商品`. Pick one convention per product and keep it.
- Where supported, `text-autospace: normal;` adds the gap in CSS. Without it, add the space in the copy.
- Use half-width digits and Latin letters, never full-width (３, ＬＩＮＥ).

## Emphasis

- Do not use italics. Han fonts have no real italic, and browsers fake a slant that looks broken.
- Emphasize with weight or color. `text-emphasis: dot;` (emphasis dots) is acceptable for editorial content, not for UI.

## Numbers, money, dates

- Money: `NT$1,084` in commerce UI, `1,084 元` in conversational copy. Thousand separators with commas.
- Dates: `2026/12/16` or `2026年12月16日`. Weekdays: `週三` or `(三)`.
- Time: `下午 3:30` in consumer UI, `15:30` in data-heavy UI.
- The Minguo year (民國115年) appears on government and banking forms. Do not use it in general product UI unless the brand does.

## Copy tone

- Consumer apps in Taiwan write in a friendly, direct register: `馬上試試`, `已加入購物車`.
- Button labels are short verb phrases of two to four characters: `確認`, `加入好友`, `前往付款`.
- Avoid Mainland terms in Taiwanese UI: 軟體 not 软件/軟件, 影片 not 視頻, 網路 not 網絡, 資訊 not 信息, 帳號 not 賬號.
