# Thai typography rules

Shared rules for any DESIGN.md in this repo that ships Thai UI. A brand file can override a value, but it should say so.

## Language tag

- Set `lang="th"`. Thai is written without spaces between words, and browsers need the tag to find word boundaries for line breaking.

## Font stack

```css
font-family: "Noto Sans Thai", "Sukhumvit Set", "Leelawadee UI", Thonburi, sans-serif;
```

- Sukhumvit Set and Thonburi ship with Apple devices, Leelawadee UI with Windows, Noto Sans Thai is the free fallback (SIL OFL). IBM Plex Sans Thai and Sarabun are other free choices.
- Modern app UI uses **loopless** Thai faces (no small loops on the letter heads), like Noto Sans Thai. Looped faces (Noto Sans Thai Looped, Sarabun) read as more traditional and suit long-form or official text.
- If the brand's Latin face has no Thai glyphs, list it first and let Thai fall through to the Thai face. Check that the two have a similar x-height; Thai often looks small next to Latin at the same size.

## Size and line height

| Use | Size | Weight | Line height |
| --- | --- | --- | --- |
| Body | 15 to 17px | 400 | 1.6 to 1.8 |
| Dense list text | 14px | 400 | 1.5 |
| Headings | 20 to 28px | 600 to 700 | 1.4 to 1.5 |

- Thai stacks vowels and tone marks above and below the consonants. Use more line height than for Latin, and never give text containers a fixed height or `overflow: hidden` that could clip the marks.
- Thai often needs about 1 to 2px more font size than Latin to look the same size.

## Letter spacing and case

- Keep `letter-spacing: 0`. Tracking breaks the stacked marks apart.
- Thai has no upper and lower case. Do not rely on `text-transform: uppercase` for emphasis in mixed Thai and English UI.

## Line breaking and spacing

- A space in Thai marks the end of a phrase or sentence, not a word. Do not insert spaces between words.
- Browsers break Thai lines with a dictionary when `lang="th"` is set. For short strings that must not break in an awkward place, insert `<wbr>` or a zero-width space at good break points.
- Do not justify Thai text.

## Numbers, money, dates

- Use Western digits in UI. Thai digits (๑๒๓) appear mainly on official documents.
- Money: `฿1,084` in commerce UI, `1,084 บาท` in sentences.
- Dates: Thai users commonly see the Buddhist Era year, which is the Gregorian year plus 543 (2026 is พ.ศ. 2569). Follow the brand; many apps show `16 ธ.ค. 2569`.

## Copy tone

- Consumer apps are polite and friendly. Sentence-final particles (ค่ะ, ครับ) appear in conversational copy but not on buttons.
- Thai strings are often longer than English; test layouts with real copy.
