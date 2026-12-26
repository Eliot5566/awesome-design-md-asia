---
name: asia-design-md
description: Style UI after a popular Asian app (Taiwan, Japan, Korea, Southeast Asia) by fetching its DESIGN.md and typography rules from awesome-design-md-asia. Use when the user wants a screen or page that looks like an Asian consumer app, names one of the brands listed here, or needs CJK, Thai or Vietnamese text set properly.
---

# Asia DESIGN.md

This skill gives you 40 DESIGN.md files measured from the public websites of popular Asian apps, plus typography rules for Asian scripts. Each file covers phone screens and desktop web pages.

## Steps

1. Pick the brand. If the user named one, use it. Otherwise choose from the table by market, category and look, say which one you chose and why in one line, and offer one alternative.
2. Fetch the files into the project root:

```bash
curl -fsSL https://raw.githubusercontent.com/Eliot5566/awesome-design-md-asia/main/design-md/<slug>/DESIGN.md -o DESIGN.md
curl -fsSL https://raw.githubusercontent.com/Eliot5566/awesome-design-md-asia/main/typography/<typography>.md -o typography-<typography>.md   # when the table lists one
```

3. Read DESIGN.md fully before writing UI: the YAML tokens, then Layout (including Desktop Layout), Components, Do's and Don'ts and the Agent Prompt Guide. Read the typography file for font stacks, line height, line breaking and number formats.
4. Build with the tokens. Use the exact hex values, sizes and radii; use the font stack as written, with the free substitute where the brand font is proprietary.
5. Keep it unofficial: fictional app name, people, products and prices; no logos, characters or brand artwork. Never imitate a real sign-in, payment or account page.
6. For a phone screen use a 390px wide layout; for desktop follow Layout > Desktop Layout. Check contrast notes in Colors and use the AA alternatives the file gives where text must be read.

## Brands

| slug | Brand | Market | Category | Look | typography |
| --- | --- | --- | --- | --- | --- |
| `dcard` | Dcard | Taiwan | Community | White post blocks on gray, translucent-black text, one sky blue | `zh-tw` |
| `momo` | momo | Taiwan | E-commerce | Magenta search pill and prices, dense promo tiles, 21px sale prices | `zh-tw` |
| `line` | LINE | Japan, Taiwan, Thailand | Messaging, sticker store | White lists, charcoal nav bar, one bright green for prices and actions | `zh-tw` |
| `mercari` | Mercari | Japan | Secondhand marketplace | Three-column photo grid, price pills on images, one red for actions | `ja` |
| `toss` | Toss | Korea | Fintech | One thing per screen, huge bold amounts, one blue button | `ko` |
| `grab` | Grab | Southeast Asia | Food delivery, super app | Food photos first, green promo ribbons, warm gray page | `id` |
| `paypay` | PayPay | Japan | Payments | Red for the brand, blue for every button, big bold Japanese headlines | `ja` |
| `muji` | MUJI | Japan | Lifestyle retail | Beige and white, square corners, no shadows, quiet gray text | `ja` |
| `uniqlo` | UNIQLO | Japan, Taiwan | Apparel e-commerce | Light-weight headings, 3:4 photos on gray, red only for sale prices | `zh-tw` |
| `traveloka` | Traveloka | Southeast Asia | Travel booking | Service icon grid, coupon cards, one blue for booking | `id` |
| `kakaotalk` | KakaoTalk | Korea | Messaging, gift shop | Yellow for the main action, a near-black button beside it, red sale percentages | `ko` |
| `rakuten` | Rakuten Ichiba | Japan | Online mall | Dense 12px text, 4px corners, one crimson for prices and actions | `ja` |
| `agoda` | Agoda | Asia | Hotel and travel booking | Blue search pill, floating white cards, red prices, green deal tags | `zh-tw` |
| `gojek` | Gojek | Indonesia | Super app | Bold green, navy sections, one color pair per service line | `id` |
| `klook` | Klook | Asia | Activities and travel experiences | One orange for search and deals, bordered photo cards, violet rating chips | `zh-tw` |
| `cookpad` | Cookpad | Japan | Recipe community | Warm beige, white recipe cards, bold titles over gray ingredients | `ja` |
| `carousell` | Carousell | Southeast Asia | Secondhand marketplace | Charcoal and gray, square listing photos, teal search, one red Sell button | - |
| `note` | note | Japan | Writing and creator platform | White pages, one near-black ink, no shadows, black for selected | `ja` |
| `musinsa` | Musinsa | Korea | Fashion e-commerce | Black and white, editorial serif titles, 4px corners, three-part red prices | - |
| `karrot` | Karrot | Korea | Neighborhood marketplace | Gray page, white 16px cards, pill search and tabs, bold prices only | `ko` |
| `kkday` | KKday | Taiwan | Tours and travel experiences | Turquoise header, round search pills, gray keyword chips, prices ending in 起 | `zh-tw` |
| `tokopedia` | Tokopedia | Indonesia | Marketplace | Dense flat feed, green for account, pink-red discount ribbons, orange savings hints | `id` |
| `oliveyoung` | Olive Young | Korea | Health and beauty retail | Frameless product cards, black rank squares, coral prices, lime BEST tags | - |
| `tiki` | Tiki | Vietnam | Marketplace | Lavender-gray page, white panels, blue actions, navy trust bar, raised ₫ | `vi` |
| `wongnai` | Wongnai | Thailand | Restaurant reviews and food guide | Blue-gray page, sky blue search and tabs, red rating badges | `th` |
| `pchome` | PChome 24h | Taiwan | Online mall | Red header, white 12px cards on gray, coral discount pills, red Montserrat prices | `zh-tw` |
| `job104` | 104 Job Bank | Taiwan | Job search | Orange search and tabs, blue titles with the keyword in red, pay and place before prose | `zh-tw` |
| `tabelog` | Tabelog | Japan | Restaurant reviews and booking | Warm off-white, sand borders, two-decimal scores, a seat calendar in every row | `ja` |
| `yahoo-japan` | Yahoo! JAPAN | Japan | Portal and news | Three dense columns, blue-bordered boxes, one-line headlines, coral phone tabs | `ja` |
| `kurly` | Kurly | Korea | Grocery delivery | Deep purple frame, tall food photos, a cart button on every card, orange only for discounts | `ko` |
| `books-tw` | Books.com.tw | Taiwan | Online bookstore | Leaf green bars, one colored frame per promotion, whole covers, red price with an outlined discount tag | `zh-tw` |
| `cake` | Cake | Taiwan | Jobs and talent | Light gray page, white 4px panels, one green for titles and buttons, job facts with line icons | `zh-tw` |
| `qiita` | Qiita | Japan | Developer community | Flat white cards on pale gray, two strengths of black, deep green buttons, square gray tags | `ja` |
| `zenn` | Zenn | Japan | Technical publishing | Pale blue page, one emoji per article in a white tile, sky blue pills, navy dark theme | `ja` |
| `suumo` | SUUMO | Japan | Housing portal | Fresh greens, white 12px cards on pale blue, a clickable map and raised buttons on desktop | `ja` |
| `ohouse` | Ohouse | Korea | Home interior community and shop | Large photos of real homes, one sky blue, gray shortcut tiles, coral countdowns | `ko` |
| `openrice` | OpenRice | Hong Kong | Restaurant guide and booking | Bold yellow header, smile and cry counts instead of stars, green time slots with reward points | `zh-tw` |
| `pantip` | Pantip | Thailand | Discussion forum | Dark by default: layered violet, lavender text, gold headings, corner ribbons | `th` |
| `tuoitre` | Tuổi Trẻ | Vietnam | Newspaper | Solid red header, uppercase section links, bold Roboto headlines, dashed lines | `vi` |
| `kompas` | Kompas.com | Indonesia | News | Black header, one steady blue, rounded photo cards, info tickers, a real dark theme | `id` |

Gallery with phone and desktop samples: https://eliot5566.github.io/awesome-design-md-asia/
