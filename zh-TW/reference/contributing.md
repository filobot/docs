# 協助改善文件

更正機器人指令、說明權限，或撰寫新的指南。請從 `filobot/docs` 中你想更新的分支，編輯美式英文的 Markdown。這裡的範例使用 `docs-v2`。

## 選擇檔案 {#choose}

若要更正內容，請編輯 `en-US/` 下的現有指南，讓讀者的書籤繼續有效。若要撰寫新指南，請先決定它要協助讀者完成什麼工作。使用英文資料夾名稱，檔名使用小寫字母和連字號，例如 `en-US/moderation/modules/reports/check-access.md`。資料夾是網址的一部分，因此不同資料夾中可以各有一個 `setup.md`。[瀏覽英文指南](https://github.com/filobot/docs/tree/docs-v2/en-US)

## 撰寫指南 {#write}

每份指南使用一個第一級標題，並在下一段寫上簡短摘要。最上方可以加入選用的 YAML 標頭來設定文章圖示。以下是完整的範例。

```markdown
---
icon: shield-check
---

# Check access to the report channel

Check whether Filo can see the channel where reports should appear.

## Review channel permissions {#check-channel}

Open the channel's permission settings and check whether Filo can view it.
```

使用名稱選擇 Lucide 圖示，例如 `shield-check` 或 `ShieldCheck`。請在文章完整路徑的英文檔案中設定，翻譯版本會沿用該圖示。如果沒有填寫圖示，或安裝的 Lucide 版本沒有該圖示，閱讀器會使用 `FileText`。[瀏覽 Lucide 圖示](https://lucide.dev/icons/)

可以使用段落、簡單清單、引言、程式碼區塊和 Markdown 表格。為每個段落標題設定不重複的 ID，例如 `{#check-channel}`，並在翻譯時保留這些 ID。使用相對路徑連結其他指南，必要時加上段落 ID。從本頁使用 `../essentials/getting-started.md#invite`，就會開啟邀請步驟。[邀請 Filo](../essentials/getting-started.md#invite)

## 連結和提示區塊 {#links-and-callouts}

外部連結請寫成 `[Filo website](https://filo.gg/)`。閱讀器會將文字顯示為可以點選的連結。使用相對路徑，例如 `[Invite Filo](../essentials/getting-started.md#invite)`，即可在讀者目前的分支和語言中開啟其他指南。

以 `>` 開頭的一行會建立資訊提示。若要選擇其他類型，請在引言的第一行加入 `[!WARN]`、`[!DANGER]`、`[!SUCCESS]`、`[!TIP]` 或 `[!IMPORTANT]`。翻譯時請保留英文標記。提示的後續每一行也要以 `>` 開頭。

```markdown
> [!WARN]
> 移除段落之前，請檢查英文指南及其翻譯。
> 請在同一個 Pull Request 中更新指向該段落的連結。
```

> [!TIP]
> 從預覽中開啟 [Filo 網站](https://filo.gg/)，即可檢查外部連結。

## 顯示 Discord 訊息 {#discord-messages}

撰寫 `discord-message` 區塊，展示成員在 Discord 中看到的內容。閱讀器會使用 Filo 的頭像和顏色繪製訊息。請將使用 Filo 的人稱為 `User`，閱讀器會將這個名稱翻譯成各種語言。每個人都會使用 Discord 的其中一個預設頭像。單則訊息只需要自己的屬性：

````markdown
```discord-message
by: User
command: /anti-spam enable
embed:
  color: main
  text: ✅ The **anti spam** module has been successfully enabled.
```
````

如果是對話，請寫上頻道名稱並列出訊息：

````markdown
```discord-message
channel: general
messages:
  - author: Zed
    text: 嗨，<@User>！我可以在哪裡閱讀規則？
  - author: User
    text: 規則在 <#規則>。
```
````

第二個範例會顯示為：

```discord-message
channel: general
messages:
  - author: Zed
    text: 嗨，<@User>！我可以在哪裡閱讀規則？
  - author: User
    text: 規則在 <#規則>。
```

| 屬性 | 加入的內容 |
| --- | --- |
| `author` | 人員的名稱。Filo 發言時請省略。 |
| `by` 和 `command` | 使用指令的人，顯示在 Filo 的回覆上方。兩個都要填寫。 |
| `text` | 訊息。若要撰寫多行，請以 `text: \|` 開頭。 |
| `embed` | 包含 `title`、`text`、`fields`、`footer` 和 `color` 的卡片。在檢舉或日誌中，使用 `server` 和 `date` 取代 `footer`，即可加入伺服器圖示。 |
| `buttons` | 由 `label` 和 `style` 組成的清單，樣式可以是 `primary`、`secondary`、`success`、`danger` 或 `link`。 |
| `menu` | 未展開的選擇選單中的文字。 |

- `fields` 中的每個項目都有 `name` 和 `value`。加入 `inline: true` 可以並排顯示多個項目。
- 可用的顏色有 `main`、`info`、`warning`、`error`、`yellow`、`green`、`warn`、`kick`、`ban`、`mute` 和 `timeout`。
- 使用 `<@User>`、`<@&管理團隊>` 和 `<#general>`，以名稱提及人員、身分組和頻道。Filo 為名稱加上連結時，請寫成 `[Zed](#)` 或 `[#general](#)`。
- 如果值以符號開頭，或包含 `: ` 或 ` #`，請加上引號，例如 `value: "#12"`。

> [!IMPORTANT]
> 請複製 Filo 實際傳送的文字。請使用虛構的名稱，絕不要使用真實人物的名稱、ID 或訊息。

翻譯時，請保留英文的屬性名稱、顏色和樣式。

## 自訂資料夾和導覽 {#folders}

新增資料夾時，請編輯 `en-US/folders.json`。使用完整的目錄路徑作為鍵值，開頭和結尾都不加斜線。例如，`"moderation/modules": { "label": "Modules", "icon": "layers", "order": 10 }` 會設定巢狀資料夾的名稱和樣式。使用 `tone`、`tint` 和 `line` 設定強調色、背景色和邊框色的十六進位值。`order` 為不小於零的數字，同層中較小的數字會排在前面。如果只需要名稱，也可以使用 `"Modules"` 這樣的字串。[英文資料夾設定](https://github.com/filobot/docs/blob/docs-v2/en-US/folders.json)

Weblate 會翻譯相同路徑的名稱。Weblate 寫入翻譯後的名稱時，請保留英文鍵值。所有語言都使用英文版本的圖示、顏色和順序。即使名稱有變更，資料夾的網址仍會使用英文路徑。[資料夾翻譯設定](https://github.com/filobot/docs/blob/docs-v2/weblate/README.md#folder-labels-and-icons)

分享文章路徑，例如 `/reference/contributing/`。連結會以收件人選擇的分支和語言開啟。如果指南只發布在 `docs-v2`，請告訴收件人在開啟連結前先選擇該分支。網站會將這些選擇分別儲存在不同的 Cookie 中。包含有效分支 ID 的舊書籤會選擇該分支，並以簡潔的文章網址重新開啟。

這個分支中的原始 Wiki 指南是 `en-US/legacy/` 裡的一般文章。對應的西班牙文和繁體中文版本位於 `es-ES/legacy/` 和 `zh-TW/legacy/`。選擇這個分支並開啟舊版文件類別即可瀏覽。[封存的檢舉指南](../legacy/modules/reports.md)

若要移除指南，請在同一個 Pull Request 中刪除英文 Markdown 檔案和所有翻譯。更新指向它的所有連結，包含翻譯指南中的連結。變更發布後，網站會從導覽和搜尋中移除該頁面。

你也可以在 `site.json` 中提議變更網站的品牌、連結目標、起始指南和主要色彩。若要變更首頁和介面文字，請編輯 `en-US/ui.json`。在 `summaries` 中保留完整的類別路徑作為鍵值，在 `links` 中保留網站連結 ID 作為鍵值。Weblate 會管理各語言 `ui.json` 中的翻譯文字。這些檔案位於公開的內容儲存庫，因此你可以直接在瀏覽器中提議修改。[網站自訂參考](https://github.com/filobot/docs/blob/docs-v2/docs/portal-settings.md) · [網站設定](https://github.com/filobot/docs/blob/docs-v2/site.json) · [英文介面](https://github.com/filobot/docs/blob/docs-v2/en-US/ui.json)

## 預覽變更 {#preview}

若要編輯正在閱讀的指南，請在文章頁首選擇 **在 GitHub 上編輯**。即使你正在檢視翻譯，編輯器也會開啟目前分支的英文原文。請使用 Weblate 更新翻譯。你也可以登入 GitHub，在目標分支開啟 `en-US/`，然後選擇指南上的鉛筆圖示，或在適當的資料夾中選擇 **Add file → Create new file**。選擇 **Preview** 檢查標題、連結和程式碼區塊。使用 **Commit changes** 儲存到新的分支。如果你沒有寫入權限，GitHub 會提供建立 fork 的選項，讓你在 Pull Request 中提議修改。[在 GitHub 上開啟英文指南](https://github.com/filobot/docs/tree/docs-v2/en-US)

GitHub 會在 Pull Request 上執行 **Check documentation**。開啟 **Checks** 分頁，查看結果和需要處理的檔案。

## 提交和翻譯 {#submit}

1. 如果你在本機編輯，請將分支推送到你的 fork 或 `filobot/docs`。在 GitHub 上，選擇目標分支（這裡是 `docs-v2`）作為 **base**，選擇你的分支作為 **compare**，然後選擇 **Create pull request**。說明這項變更能協助完成什麼工作，以及你如何確認指令或權限。[將你的分支與 docs-v2 比較](https://github.com/filobot/docs/compare/docs-v2...docs-v2)
2. 變更合併後，英文指南就可以立即發布。在相同的文章網址中，使用其他語言的讀者會先看到英文，直到第一份翻譯完成。在此期間，現有指南會保留上一次的翻譯內容。
3. 連接專案元件後，請使用 Weblate 修訂翻譯。它的 Pull Request 會將翻譯後的 Markdown 放回該語言資料夾中相同的相對路徑，例如 `zh-TW/`。合併前，請檢查用詞、程式碼範例和段落 ID。[Filo 的 Weblate 流程](https://github.com/filobot/docs/blob/docs-v2/weblate/README.md)
