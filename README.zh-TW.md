# Awesome Asia DESIGN.md

[English](README.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md)

一組給 AI 程式代理看的 DESIGN.md，讓它知道亞洲熱門 App 長什麼樣子，包括大多數設計檔都略過的部分：中文、日文、韓文該怎麼排版。

把檔案放進專案，請代理照著做，它做出來的畫面就會像 LINE 的貼圖商店、Mercari 的二手市集或 Toss 的轉帳流程，而不是一套歐美 SaaS 後台。

![依照 LINE、Mercari、Toss 三份檔案做出的範例畫面](docs/hero.png)

*每張都是依照對應 DESIGN.md 做出的範例畫面。App 名稱、商品和價格都是虛構的，沒有使用任何品牌圖像。*

## 為什麼做這個

[awesome-design-md](https://github.com/VoltAgent/awesome-design-md) 收集了很多知名品牌的 DESIGN.md，但幾乎都是歐美網站。亞洲消費型 App 的樣子不一樣：列表更密、只用一個強烈的品牌色、底部分頁列、價格標在商品照片上，文字則是中日韓文，斷行、標點、間距各有規則。只學過歐美做法的代理很容易做錯。

這裡每一份檔案都：

- **實際量測，不靠猜。** 顏色、字級、圓角都來自品牌公開網站的實際樣式，量測頁面和日期寫在 `Sources & Measurement` 一節。
- **懂中日韓文。** 每份都連到共用的[繁體中文](cjk/zh-tw.md)、[日文](cjk/ja.md)、[韓文](cjk/ko.md)排版規則：字型堆疊、行高、字距、標點和數字格式。
- **通過 lint。** 每份都通過 `npx @google/design.md lint`，零錯誤，CI 每次都會檢查。

## 收錄品牌

| 品牌 | 市場 | 類別 | 一句話特色 |
| --- | --- | --- | --- |
| [LINE](design-md/line/) | 日、台、泰 | 通訊、貼圖商店 | 白色列表、深灰導覽列、一個亮綠色標示價格與主要動作 |
| [Mercari](design-md/mercari/) | 日 | 二手市集 | 三欄商品照片格、價格標在照片上、一個紅色負責所有動作 |
| [Toss](design-md/toss/) | 韓 | 金融 | 一個畫面一件事、超大粗體金額、一顆藍色按鈕 |

接下來：PayPay、MUJI、UNIQLO、KakaoTalk、Dcard、蝦皮、Grab。[投票或提出想要的品牌](../../issues)。

## 使用方式

1. 把 `design-md/<品牌>/DESIGN.md` 複製到專案根目錄。
2. 告訴代理：「所有介面都照 DESIGN.md 做。」
3. 介面是中日韓文的話，把 `cjk/` 裡對應的檔案也放進去並提一下。

Claude Code、Codex、Cursor、Gemini CLI、Google Stitch 等會讀專案檔案的代理都能用。

把設計數值轉成程式碼：

```bash
npx @google/design.md export --format css-tailwind design-md/toss/DESIGN.md
```

## 基本原則

- 這些是非官方的設計分析，與文中提到的公司沒有任何關聯，也未獲其認可。請見 [DISCLAIMER.md](DISCLAIMER.md)。
- 不包含任何商標、角色、插畫、截圖或專屬字型。品牌使用專屬字型時，檔案會寫出可替代的免費字型。
- 品牌公開的設計系統若條款只允許瀏覽，就不拿來當作資料來源。

## 參與貢獻

歡迎附上量測來源的修正。新品牌請先開 issue。請見 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 授權

本 repo 的文字採 [MIT](LICENSE) 授權。品牌名稱與商標屬於各自的所有人。
