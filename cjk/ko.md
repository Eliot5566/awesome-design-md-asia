# Korean typography rules

Shared rules for any DESIGN.md in this repo that ships Korean UI. A brand file can override a value, but it should say so.

## Language tag

- Set `lang="ko"` on the page. Pan-CJK fonts use it to choose Korean forms, and some line-breaking behavior depends on it.

## Font stack

```css
font-family: Pretendard, "Apple SD Gothic Neo", "Noto Sans KR", "Malgun Gothic", sans-serif;
```

- Pretendard is a free font (SIL OFL) used widely by Korean product teams and works as a neutral stand-in for most proprietary brand faces.
- Apple SD Gothic Neo is the iOS and macOS system font, Malgun Gothic the Windows one, Noto Sans KR the free fallback.

## Size, weight and line height

| Use | Size | Weight | Line height |
| --- | --- | --- | --- |
| Body | 15 to 17px | 400 to 500 | 1.5 to 1.6 |
| Dense list text | 13 to 14px | 400 | 1.45 |
| Headings | 20 to 30px | 700 | 1.3 to 1.4 |
| Minimum | 11px (captions), 13px (text) | | |

## Letter spacing

- Korean product UI commonly uses slight negative tracking: about `-0.01em` to `-0.02em` for body text and up to `-0.03em` for large headings. This is the opposite of the Chinese and Japanese rules, so do not copy it across languages.

## Line breaking

- Korean separates words with spaces. Always set `word-break: keep-all;` so a word is not split across lines. Without it, browsers break between any two syllables.
- Pair it with `overflow-wrap: anywhere;` for long URLs and numbers.

## Punctuation

- Korean UI uses Western punctuation: , . ? ! and straight or curly quotes. Do not use full-width CJK punctuation.

## Emphasis

- Do not use italics on Hangul. Emphasize with weight or color.

## Numbers, money, dates

- Money: `1,084원`, unit after the number with no space. Large amounts often use 만 and 억: `3만 원`, `1억 2,000만 원`.
- Dates: `2026. 12. 16.` or `12월 16일 (수)`.
- Time: `오후 3:30` in consumer UI.

## Copy tone

- Consumer apps write in the polite 해요체 register: `송금했어요`, `확인해 주세요`. Avoid stiff 합니다체 unless the brand uses it.
- Button labels are short verb phrases: `확인`, `다음`, `보내기`.
