# Awesome DESIGN.md Asia

[English](README.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md)

[![Brands](https://img.shields.io/badge/DESIGN.md-40_brands-111?style=flat-square)](#collection) [![Phone + desktop](https://img.shields.io/badge/samples-phone_%2B_desktop-111?style=flat-square)](#collection) [![lint](https://github.com/Eliot5566/awesome-design-md-asia/actions/workflows/lint.yml/badge.svg)](https://github.com/Eliot5566/awesome-design-md-asia/actions/workflows/lint.yml) [![License: MIT](https://img.shields.io/badge/license-MIT-111?style=flat-square)](LICENSE) [![Stars](https://img.shields.io/github/stars/Eliot5566/awesome-design-md-asia?style=flat-square)](https://github.com/Eliot5566/awesome-design-md-asia/stargazers)

一組給 AI 程式代理看的 DESIGN.md，讓它知道亞洲熱門 App 長什麼樣子，從東京、台北到雅加達都有。也包括大多數設計檔都略過的部分：中文、日文、韓文、泰文、越南文該怎麼排版。

把檔案放進專案，請代理照著做，它做出來的畫面就會像台灣的購物 App、韓國的金融流程或東南亞的外送 App，而不是一套歐美 SaaS 後台。

**[瀏覽網站圖庫 →](https://eliot5566.github.io/awesome-design-md-asia/)** 所有品牌一頁看完，色票可以直接點擊複製，也有手機版和電腦版範例。

![依照四十份 DESIGN.md 做出的範例畫面](docs/hero.png)

*依照每份 DESIGN.md 做出的手機畫面（390 px）。App 名稱、商品和價格都是虛構的，沒有使用任何品牌圖像。*

每個品牌也都有電腦版網頁範例（1280 px）。同一份 DESIGN.md 同時適用手機和網頁：每份檔案都有從品牌電腦版網站量測的「Desktop Layout」段落，以及中間尺寸的響應式規則。

![依照同樣四十份 DESIGN.md 做出的電腦版網頁](docs/hero-desktop.png)

## 有沒有 DESIGN.md 的差別

![同一句提示，分別交給沒有和有 DESIGN.md 的全新代理：Toss、Mercari、momo](docs/comparison.png)

同一句提示，每次都用全新的代理、沒有其他上下文（[提示詞](prompts/demo.md)、[HTML](docs/comparison/)）。沒有這份檔案時，代理已經做得出對的畫面類型，但品牌細節是用猜的：momo 變成橘紅色而不是桃紅色，Toss 轉帳畫面出現淺藍按鈕和彩色頭像，Mercari 的搜尋頁用了自己的分頁和標籤樣式。有了檔案，顏色、字級和元件形狀都照著實測數值。

## 為什麼做這個

[awesome-design-md](https://github.com/VoltAgent/awesome-design-md) 收集了很多知名品牌的 DESIGN.md，但幾乎都是歐美網站。亞洲消費型 App 的樣子不一樣：列表更密、只用一個強烈的品牌色、底部分頁列、價格標在商品照片上、促銷標籤，文字的斷行、標點、間距也各有規則。只學過歐美做法的代理很容易做錯。

這裡每一份檔案都：

- **實際量測，不靠猜。** 顏色、字級、圓角都來自品牌公開網站的實際樣式，量測頁面和日期寫在 `Sources & Measurement` 一節；沒量到的值會標成建議值。
- **懂各國文字。** 每份都連到該市場語言的[排版規則](#排版規則)。
- **通過 lint。** 每份都通過 `npx @google/design.md lint`，零錯誤，CI 每次都會檢查。

## 收錄品牌

| 品牌 | 市場 | 類別 | 一句話特色 |
| --- | --- | --- | --- |
| [Dcard](design-md/dcard/) | 台灣 | 社群 | 灰底上的白色文章區塊、半透明黑字、一個天藍色 |
| [momo](design-md/momo/) | 台灣 | 電商 | 洋紅色搜尋框和價格、密集的促銷磚、21px 特價 |
| [LINE](design-md/line/) | 日本、台灣、泰國 | 通訊、貼圖商店 | 白色列表、深灰導覽列、一個亮綠色標示價格與主要動作 |
| [Mercari](design-md/mercari/) | 日本 | 二手市集 | 三欄商品照片格、價格標在照片上、一個紅色負責所有動作 |
| [Toss](design-md/toss/) | 韓國 | 金融 | 一個畫面一件事、超大粗體金額、一顆藍色按鈕 |
| [Grab](design-md/grab/) | 東南亞 | 外送、超級 App | 食物照片優先、綠色促銷緞帶、暖灰底色 |
| [PayPay](design-md/paypay/) | 日本 | 行動支付 | 紅色代表品牌、按鈕一律藍色、大字粗體日文標題 |
| [MUJI](design-md/muji/) | 日本 | 生活雜貨 | 米色與白色、直角、沒有陰影、安靜的灰色文字 |
| [UNIQLO](design-md/uniqlo/) | 日本、台灣 | 服飾電商 | 細字標題、灰底 3:4 商品照、紅色只給特價 |
| [Traveloka](design-md/traveloka/) | 東南亞 | 旅遊訂房 | 服務圖示格、優惠券卡片、一個訂購用的藍色 |
| [KakaoTalk](design-md/kakaotalk/) | 韓國 | 通訊、送禮商城 | 主要動作用黃色、旁邊配近黑色按鈕、紅色折扣百分比 |
| [樂天市場](design-md/rakuten/) | 日本 | 網路商城 | 密集的 12px 文字、4px 圓角、價格和主要動作用同一個深紅色 |
| [Agoda](design-md/agoda/) | 亞洲 | 訂房、旅遊 | 藍色膠囊搜尋鈕、浮起的白色卡片、紅色價格、綠色優惠標籤 |
| [Gojek](design-md/gojek/) | 印尼 | 超級 App | 鮮綠色、深藍區塊、每條服務線一組配色 |
| [Klook](design-md/klook/) | 亞洲 | 旅遊體驗、景點門票 | 搜尋和優惠只用一個橘色、帶細框的照片卡、紫色評分標籤 |
| [Cookpad](design-md/cookpad/) | 日本 | 食譜社群 | 溫暖的米色、白色食譜卡、粗體標題配灰色食材行 |
| [Carousell](design-md/carousell/) | 東南亞 | 二手市集 | 炭灰與淺灰、正方形商品照、藍綠色搜尋、唯一的紅色「出售」按鈕 |
| [note](design-md/note/) | 日本 | 寫作與創作平台 | 純白頁面、單一近黑墨色、沒有陰影、選取狀態用黑色 |
| [Musinsa](design-md/musinsa/) | 韓國 | 時尚電商 | 黑白配色、雜誌感襯線標題、4px 圓角、三段式紅色售價 |
| [Karrot](design-md/karrot/) | 韓國 | 社區二手市集 | 灰底白卡（16px 圓角）、膠囊形搜尋與分頁、只有價格是粗體 |
| [KKday](design-md/kkday/) | 台灣 | 行程與旅遊體驗 | 土耳其藍頁首、圓形搜尋框、灰色關鍵字標籤、價格以「起」結尾 |
| [Tokopedia](design-md/tokopedia/) | 印尼 | 電商平台 | 密集扁平的商品流、綠色帳號按鈕、粉紅折扣緞帶、橘色省錢提示 |
| [Olive Young](design-md/oliveyoung/) | 韓國 | 美妝保養零售 | 無框商品卡、黑色排名方塊、珊瑚色售價、萊姆綠 BEST 標籤 |
| [Tiki](design-md/tiki/) | 越南 | 電商平台 | 淡紫灰底白色面板、藍色操作、深藍保證列、上標的 ₫ |
| [Wongnai](design-md/wongnai/) | 泰國 | 餐廳評論與美食指南 | 藍灰底、天藍色搜尋與分頁、紅色評分標籤 |
| [PChome 24h](design-md/pchome/) | 台灣 | 線上購物 | 紅色頁首、灰底白色 12px 卡片、珊瑚色折扣標籤、紅色 Montserrat 價格 |
| [104 人力銀行](design-md/job104/) | 台灣 | 求職 | 橘色搜尋與分頁、藍色職稱搭紅色關鍵字、先列地點與薪資再談描述 |
| [食べログ](design-md/tabelog/) | 日本 | 餐廳評論與訂位 | 暖白底、沙色框線、兩位小數評分、每列都有空位日曆 |
| [Yahoo! JAPAN](design-md/yahoo-japan/) | 日本 | 入口網站與新聞 | 密集三欄、藍框方塊、一行標題、手機版珊瑚色分頁 |
| [Kurly](design-md/kurly/) | 韓國 | 生鮮配送 | 深紫色外框、直式食物照、每張卡片都有加入購物車、橘色只給折扣 |
| [博客來](design-md/books-tw/) | 台灣 | 網路書店 | 葉綠色導覽、每檔活動一種框色、書封完整呈現、紅色價格搭外框折扣標 |
| [Cake](design-md/cake/) | 台灣 | 求職與人才 | 淺灰底、白色 4px 面板、職稱與按鈕同一種綠、線條圖示列出職缺條件 |
| [Qiita](design-md/qiita/) | 日本 | 工程師社群 | 淺灰底白色卡片、兩種濃度的黑字、深綠按鈕、方形灰色標籤 |
| [Zenn](design-md/zenn/) | 日本 | 技術寫作平台 | 淡藍底、每篇文章一個表情符號、天藍色膠囊按鈕、深藍夜間主題 |
| [SUUMO](design-md/suumo/) | 日本 | 房屋資訊 | 清爽綠色、淡藍底白色 12px 卡片、電腦版有可點選的地圖與立體按鈕 |
| [오늘의집 (Ohouse)](design-md/ohouse/) | 韓國 | 居家社群與商店 | 真實住家大照片、單一天藍色、灰色捷徑圖示、珊瑚色倒數 |
| [OpenRice](design-md/openrice/) | 香港 | 餐廳指南與訂座 | 亮黃頁首、用笑臉哭臉數代替星等、綠色訂座時段附積分 |
| [Pantip](design-md/pantip/) | 泰國 | 討論區 | 預設就是深色：層層紫色、薰衣草色文字、金色標題、角落緞帶 |
| [Tuổi Trẻ](design-md/tuoitre/) | 越南 | 報紙 | 實心紅色頁首、全大寫版面連結、粗體 Roboto 標題、虛線分隔 |
| [Kompas.com](design-md/kompas/) | 印尼 | 新聞 | 黑色頁首、單一穩重藍色、圓角圖片卡片、資訊小卡、完整深色主題 |

接下來：蝦皮、Naver、Coupang、Pinkoi、ZOZOTOWN。這次因為登入牆、機器人驗證或電腦版頁面被擋，沒辦法完整量測它們的公開頁面。[提出想要的品牌](../../issues/new?template=brand-request.yml)或[回報數值錯誤](../../issues/new?template=correction.yml)。

## 排版規則

每份品牌檔都會連到的共用規則：字型堆疊、行高、字距、斷行、標點，以及數字、貨幣、日期格式。

| 檔案 | 語言 |
| --- | --- |
| [typography/zh-tw.md](typography/zh-tw.md) | 繁體中文（台灣） |
| [typography/ja.md](typography/ja.md) | 日文 |
| [typography/ko.md](typography/ko.md) | 韓文 |
| [typography/th.md](typography/th.md) | 泰文 |
| [typography/vi.md](typography/vi.md) | 越南文 |
| [typography/id.md](typography/id.md) | 印尼文、馬來文 |

## 每個品牌資料夾裡有什麼

- `DESIGN.md`：開頭是 YAML token（顏色、字體、圓角、間距、元件），接著是概覽、顏色、字體（含中日韓或各文字的排版規則）、版面（含電腦版版面）、陰影、形狀、動態、語氣、元件、該做與不該做、響應式、可直接使用的 Agent Prompt Guide、資料來源與量測方式，以及已知缺口。
- `preview/screen.html` 和 `preview/desktop.html`：依照檔案做出的手機畫面（390 px）和電腦版網頁（1280 px），附 PNG。
- `preview/screen-dark.html`：官網本身有深色主題的七個品牌（Toss、Mercari、note、Karrot、Carousell、Zenn、Kompas.com）附上深色手機畫面，數值都是實際量的。其他品牌的網站沒有深色主題，所以不自己編。
- `preview/tokens.html`：把所有顏色、字級、圓角、間距和元件放在同一頁，直接從 YAML 產生，不會跟檔案對不上。
- `README.md`：簡短說明和兩張範例畫面。

## 使用方式

一行指令，不用安裝：

```bash
curl -fsSL https://raw.githubusercontent.com/Eliot5566/awesome-design-md-asia/main/design-md/toss/DESIGN.md -o DESIGN.md
```

把 `toss` 換成 `design-md/` 裡任一個資料夾名稱即可。也可以照下面的步驟：

1. 把 `design-md/<品牌>/DESIGN.md` 複製到專案根目錄。
2. 告訴代理：「所有介面都照 DESIGN.md 做。」
3. 介面是亞洲語言的話，把 `typography/` 裡對應的檔案也放進去並提一下。
4. 說清楚要做手機畫面還是電腦版網頁。寬螢幕時，代理會照「Desktop Layout」和「Responsive Behavior」兩段來排版。

Claude Code、Codex、Cursor、Gemini CLI、Google Stitch 等會讀專案檔案的代理都能用。

把設計數值轉成程式碼：

```bash
npx @google/design.md export --format css-tailwind design-md/toss/DESIGN.md
```

### 當成 Claude Code skill 使用

[`skill/asia-design-md`](skill/asia-design-md/SKILL.md) 列出每個品牌的市場、風格和對應的排版檔，並告訴代理怎麼下載和照著做。把資料夾複製到 `~/.claude/skills/`（或專案的 `.claude/skills/`），再說「做一個像韓國金融 App 的結帳畫面」，代理就會自己挑品牌、下載 DESIGN.md 並照著做。

## 基本原則

- 這些是非官方的設計分析，與文中提到的公司沒有任何關聯，也未獲其認可。請見 [DISCLAIMER.md](DISCLAIMER.md)。
- 不包含任何商標、角色、插畫、截圖或專屬字型。品牌使用專屬字型時，檔案會寫出可替代的免費字型。
- 品牌公開的設計系統若條款只允許瀏覽，或限定只能用在自家平台，就不拿來當作資料來源。

## 參與貢獻

歡迎附上量測來源的修正。新品牌請先開 issue。請見 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 授權

本 repo 的文字採 [MIT](LICENSE) 授權。品牌名稱與商標屬於各自的所有人。
