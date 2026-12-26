# Awesome DESIGN.md Asia

[English](README.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md)

[![Brands](https://img.shields.io/badge/DESIGN.md-40_brands-111?style=flat-square)](#collection) [![Phone + desktop](https://img.shields.io/badge/samples-phone_%2B_desktop-111?style=flat-square)](#collection) [![lint](https://github.com/Eliot5566/awesome-design-md-asia/actions/workflows/lint.yml/badge.svg)](https://github.com/Eliot5566/awesome-design-md-asia/actions/workflows/lint.yml) [![License: MIT](https://img.shields.io/badge/license-MIT-111?style=flat-square)](LICENSE) [![Stars](https://img.shields.io/github/stars/Eliot5566/awesome-design-md-asia?style=flat-square)](https://github.com/Eliot5566/awesome-design-md-asia/stargazers)

東京から台北、ジャカルタまで、アジアの人気アプリの見た目を AI コーディングエージェントに伝えるための DESIGN.md 集です。多くのデザインファイルが触れていない、日本語・中国語・韓国語・タイ語・ベトナム語の組版ルールも含めています。

プロジェクトに置いてエージェントに従うよう指示すれば、欧米の SaaS 管理画面のような汎用的な画面ではなく、台湾の EC アプリ、韓国のフィンテック、東南アジアのフードデリバリーのような画面を作れるようになります。

**[ギャラリーサイトを見る →](https://eliot5566.github.io/awesome-design-md-asia/)** 全ブランドを 1 ページで比較でき、カラーはクリックでコピー、スマホ版と PC 版のサンプルもあります。

![40 の DESIGN.md から作ったサンプル画面](docs/hero.png)

*各 DESIGN.md に従って作ったスマホ画面（390 px）です。アプリ名・商品・価格は架空のもので、ブランドのイラストや素材は使っていません。*

各ブランドには PC 向け Web ページ（1280 px）のサンプルもあります。1 つの DESIGN.md でスマホと Web の両方をカバーします。各ファイルには、ブランドの PC サイトから計測した「Desktop Layout」セクションと、中間サイズのレスポンシブルールがあります。

![同じ 40 の DESIGN.md から作った PC 向けページ](docs/hero-desktop.png)

## DESIGN.md のあり・なし

![同じプロンプトを DESIGN.md なし・ありの新しいエージェントに渡した結果（Toss、メルカリ、momo）](docs/comparison.png)

同じプロンプトを、毎回新しいエージェントにほかの文脈なしで渡しました（[プロンプト](prompts/demo.md)、[HTML](docs/comparison/)）。ファイルがなくても画面の種類は合っていますが、ブランドの細部は推測になります。momo はマゼンタではなくオレンジがかった赤になり、Toss の送金画面は薄い青のボタンと色付きのアイコン、メルカリの検索画面は独自のタブやチップになりました。ファイルがあると、色・文字サイズ・部品の形が実測値どおりになります。

## なぜ作ったか

[awesome-design-md](https://github.com/VoltAgent/awesome-design-md) には有名ブランドの DESIGN.md が集まっていますが、ほとんどが欧米の Web サービスです。アジアの消費者向けアプリは見た目が違います。リストの密度が高く、ブランドカラーは一色に絞られ、下部にタブバーがあり、価格は商品写真の上に、セールはリボンで表示されます。さらに各言語には改行・約物・スペースの独自ルールがあり、欧米のパターンしか知らないエージェントはそこで間違えます。

ここにあるファイルはすべて:

- **実測ベース。** 色・文字サイズ・角丸は各ブランドの公開サイトの計算済みスタイルから取得し、ページと日付を `Sources & Measurement` 節に記載しています。計測していない値は推奨値と明記しています。
- **各言語の組版に対応。** 市場の言語に合わせた[組版ルール](#組版ルール)にリンクしています。
- **Lint 済み。** すべて `npx @google/design.md lint` でエラー 0 件。CI で毎回チェックします。

## 収録ブランド

| ブランド | 市場 | カテゴリ | ひとことで |
| --- | --- | --- | --- |
| [Dcard](design-md/dcard/) | 台湾 | コミュニティ | グレー地に白い投稿ブロック、半透明の黒文字、スカイブルー一色 |
| [momo](design-md/momo/) | 台湾 | EC | マゼンタの検索窓と価格、密なキャンペーンタイル、21px のセール価格 |
| [LINE](design-md/line/) | 日本・台湾・タイ | メッセージ、スタンプストア | 白いリスト、チャコールのナビバー、価格とアクションは明るい緑一色 |
| [Mercari](design-md/mercari/) | 日本 | フリマ | 3 列の写真グリッド、写真上の価格ラベル、アクションは赤一色 |
| [Toss](design-md/toss/) | 韓国 | フィンテック | 1 画面 1 メッセージ、大きく太い金額、青いボタンひとつ |
| [Grab](design-md/grab/) | 東南アジア | フードデリバリー | 料理写真が主役、緑のプロモリボン、温かみのあるグレー地 |
| [PayPay](design-md/paypay/) | 日本 | 決済 | 赤はブランド、ボタンはすべて青、大きく太い日本語見出し |
| [MUJI](design-md/muji/) | 日本 | 生活雑貨 | 生成りと白、角丸なし、影なし、静かなグレーの文字 |
| [UNIQLO](design-md/uniqlo/) | 日本・台湾 | アパレル EC | 細いウエイトの見出し、グレー地に 3:4 の写真、赤はセール価格だけ |
| [Traveloka](design-md/traveloka/) | 東南アジア | 旅行予約 | サービスアイコンのグリッド、クーポンカード、予約用の青ひとつ |
| [KakaoTalk](design-md/kakaotalk/) | 韓国 | メッセージ、ギフト | メインのアクションは黄色、隣にほぼ黒のボタン、割引率は赤 |
| [楽天市場](design-md/rakuten/) | 日本 | ネット通販モール | 12px の高密度な文字、角丸 4px、価格とアクションは同じ深い赤 |
| [Agoda](design-md/agoda/) | アジア | ホテル・旅行予約 | 青いピル型の検索ボタン、浮いた白いカード、赤い価格、緑のお得タグ |
| [Gojek](design-md/gojek/) | インドネシア | スーパーアプリ | 鮮やかな緑、紺色のセクション、サービスごとに 1 組の配色 |
| [Klook](design-md/klook/) | アジア | 旅行・体験予約 | 検索とお得タグだけオレンジ、細い枠の写真カード、紫の評価チップ |
| [Cookpad](design-md/cookpad/) | 日本 | レシピコミュニティ | 温かみのあるベージュ、白いレシピカード、太字タイトルとグレーの材料 |
| [Carousell](design-md/carousell/) | 東南アジア | フリマ | チャコールとグレー、正方形の商品写真、青緑の検索、赤い「出品」ボタン 1 つ |
| [note](design-md/note/) | 日本 | 執筆・クリエイタープラットフォーム | 白いページ、ほぼ黒の 1 色、影なし、選択中は黒 |
| [Musinsa](design-md/musinsa/) | 韓国 | ファッション EC | 白黒、雑誌風のセリフ見出し、角丸 4px、3 段の赤い価格表示 |
| [Karrot](design-md/karrot/) | 韓国 | 地域のフリマ | グレーの背景に角丸 16px の白カード、ピル型の検索とタブ、価格だけ太字 |
| [KKday](design-md/kkday/) | 台湾 | ツアー・旅行体験 | ターコイズのヘッダー、丸い検索欄、グレーのキーワードチップ、価格は「起」付き |
| [Tokopedia](design-md/tokopedia/) | インドネシア | マーケットプレイス | 密度の高いフラットなフィード、アカウントは緑、ピンクレッドの割引リボン |
| [Olive Young](design-md/oliveyoung/) | 韓国 | ヘルス＆ビューティー | 枠のない商品カード、黒い順位マス、コーラルの価格、ライムの BEST タグ |
| [Tiki](design-md/tiki/) | ベトナム | マーケットプレイス | ラベンダーグレーの背景に白いパネル、青い操作、紺の安心バー、上付きの ₫ |
| [Wongnai](design-md/wongnai/) | タイ | レストランレビュー・グルメガイド | 青みのグレー背景、スカイブルーの検索とタブ、赤い評価バッジ |
| [PChome 24h](design-md/pchome/) | 台湾 | オンラインモール | 赤いヘッダー、グレー地に白い 12px カード、コーラルの割引ピル、赤い Montserrat の価格 |
| [104 Job Bank](design-md/job104/) | 台湾 | 求人検索 | オレンジの検索とタブ、青い職種名に赤いキーワード、勤務地と給与を先に表示 |
| [食べログ](design-md/tabelog/) | 日本 | レストランレビュー・予約 | 温かみのあるオフホワイト、砂色の罫線、小数点 2 桁の点数、各行に空席カレンダー |
| [Yahoo! JAPAN](design-md/yahoo-japan/) | 日本 | ポータル・ニュース | 情報量の多い 3 カラム、青い罫線のボックス、1 行見出し、スマホはコーラルのタブ |
| [Kurly](design-md/kurly/) | 韓国 | 生鮮食品の配送 | 深い紫の枠、縦長の食品写真、全カードにカートボタン、オレンジは割引だけ |
| [博客来](design-md/books-tw/) | 台湾 | オンライン書店 | 葉の緑のバー、企画ごとの色枠、表紙は全体を表示、赤い価格と枠付きの割引タグ |
| [Cake](design-md/cake/) | 台湾 | 求人・人材 | 薄いグレー地に白い 4px パネル、職種名とボタンは同じ緑、線アイコンで条件を表示 |
| [Qiita](design-md/qiita/) | 日本 | エンジニアコミュニティ | 薄いグレー地に平らな白カード、濃さ 2 段階の黒、深い緑のボタン、四角いグレーのタグ |
| [Zenn](design-md/zenn/) | 日本 | 技術記事の投稿 | 淡い青の背景、記事ごとに絵文字 1 つの白タイル、空色のピル、紺のダークテーマ |
| [SUUMO](design-md/suumo/) | 日本 | 不動産ポータル | さわやかな緑、淡い青地に白い 12px カード、PC は地図と立体ボタン |
| [Ohouse (오늘의집)](design-md/ohouse/) | 韓国 | インテリアのコミュニティ・通販 | 実際の家の大きな写真、空色 1 色、グレーのショートカット、コーラルのカウントダウン |
| [OpenRice](design-md/openrice/) | 香港 | レストランガイド・予約 | 鮮やかな黄色のヘッダー、星の代わりに笑顔と泣き顔の数、ポイント付きの緑の予約枠 |
| [Pantip](design-md/pantip/) | タイ | 掲示板 | 標準でダーク：重なる紫、ラベンダーの文字、金色の見出し、角のリボン |
| [Tuổi Trẻ](design-md/tuoitre/) | ベトナム | 新聞 | 赤一色のヘッダー、大文字のセクションリンク、太い Roboto の見出し、破線の区切り |
| [Kompas.com](design-md/kompas/) | インドネシア | ニュース | 黒いヘッダー、落ち着いた青 1 色、角丸の写真カード、情報ティッカー、ダークテーマ |

次の候補: Shopee、Naver、Coupang、Pinkoi、ZOZOTOWN。今回はログイン画面、ボット対策、PC 版ページのブロックのため公開ページを十分に計測できませんでした。[ブランドをリクエスト](../../issues/new?template=brand-request.yml)、[値の誤りを報告](../../issues/new?template=correction.yml)。

## 組版ルール

各ブランドファイルが参照する共通ルールです。フォント指定、行間、字間、改行、約物、数字・通貨・日付の書式をまとめています。

| ファイル | 言語 |
| --- | --- |
| [typography/zh-tw.md](typography/zh-tw.md) | 繁体字中国語(台湾) |
| [typography/ja.md](typography/ja.md) | 日本語 |
| [typography/ko.md](typography/ko.md) | 韓国語 |
| [typography/th.md](typography/th.md) | タイ語 |
| [typography/vi.md](typography/vi.md) | ベトナム語 |
| [typography/id.md](typography/id.md) | インドネシア語・マレー語 |

## 各ブランドのフォルダの中身

- `DESIGN.md`：YAML のトークン（色、文字、角丸、余白、コンポーネント）のあとに、概要、色、文字（CJK や各文字の組版ルール付き）、レイアウト（PC 版レイアウトを含む）、影、形、モーション、トーン、コンポーネント、Do's and Don'ts、レスポンシブ、そのまま使えるプロンプト集（Agent Prompt Guide）、出典と計測方法、未計測の項目が続きます。
- `preview/screen.html` と `preview/desktop.html`：ファイルどおりに作ったスマホ画面（390 px）と PC 向けページ（1280 px）。PNG 付き。
- `preview/screen-dark.html`：サイト自体にダークテーマがある 7 ブランド（Toss、メルカリ、note、Karrot、Carousell、Zenn、Kompas.com）は、実測したダーク用の値でスマホ画面も作りました。ほかのブランドは Web にダークテーマがないため、作っていません。
- `preview/tokens.html`：色、文字スタイル、角丸、余白、コンポーネントを 1 ページにまとめたもの。YAML から生成するのでファイルとずれません。
- `README.md`：短い説明と 2 枚のサンプル画面。

## 使い方

インストール不要、1 行で取得できます：

```bash
curl -fsSL https://raw.githubusercontent.com/Eliot5566/awesome-design-md-asia/main/design-md/toss/DESIGN.md -o DESIGN.md
```

`toss` を `design-md/` 内の任意のフォルダ名に置き換えてください。手順で行う場合：

1. `design-md/<ブランド>/DESIGN.md` をプロジェクトのルートにコピーします。
2. エージェントに「UI はすべて DESIGN.md に従って」と伝えます。
3. アジアの言語の UI なら、`typography/` の該当ファイルも置いて指示に含めます。
4. スマホ画面か PC 向け Web ページかを伝えます。広い画面では「Desktop Layout」と「Responsive Behavior」のセクションが使われます。

Claude Code、Codex、Cursor、Gemini CLI、Google Stitch など、プロジェクトのファイルを読むエージェントで使えます。

トークンをコードに変換するには:

```bash
npx @google/design.md export --format css-tailwind design-md/toss/DESIGN.md
```

### Claude Code のスキルとして使う

[`skill/asia-design-md`](skill/asia-design-md/SKILL.md) には全ブランドの市場・見た目・組版ファイルが載っていて、エージェントにダウンロードと使い方を指示します。フォルダを `~/.claude/skills/`（またはプロジェクトの `.claude/skills/`）にコピーし、「韓国のフィンテックアプリ風の決済画面」のように頼むと、エージェントがブランドを選んで DESIGN.md を取得し、それに沿って作ります。

## ルール

- 非公式のデザイン分析です。記載の企業とは関係がなく、承認も受けていません。[DISCLAIMER.md](DISCLAIMER.md) をご覧ください。
- ロゴ、キャラクター、イラスト、スクリーンショット、専用フォントは含みません。専用フォントを使うブランドには無料の代替フォントを記載しています。
- 閲覧のみ、または自社プラットフォームでの利用のみを許可する規約で公開されているデザインシステムは、情報源として使っていません。

## コントリビュート

計測した根拠付きの修正を歓迎します。新しいブランドはまず issue で提案してください。[CONTRIBUTING.md](CONTRIBUTING.md) をご覧ください。

## ライセンス

このリポジトリのテキストは [MIT](LICENSE) です。ブランド名と商標は各所有者に帰属します。
