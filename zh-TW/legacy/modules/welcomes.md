# Welcomes

本指南介紹 Filo 的舊版本。

## 關於本模組 {#about-the-module}

本模組可以為剛進入伺服器的人發佈一條訊息.

> 我們強烈建議你使用本模組來管理社群.

## Getting Started {#getting-started}

在繼續之前，您必須考慮一系列可能影響您執行的任何操作因素:

- Filo 需要以下進階權限: `VIEW_CHANNEL`, `SEND_MESSAGES` 和 `EMBED_LINKS`.

- Filo 需要要此項基礎權限: `VIEW_CHANNEL`.

- 在執行本主題的指令前，你需要此項權限： `ADMINISTRATOR`.

## 常見錯誤 {#module-exceptions}

如果在使用本模組時，如果你沒有開啟下列敘述，你將會得到錯誤:

- 如果 Filo 沒有以下權限： `VIEW_CHANNEL`, `SEND_MESSAGES` 和 `EMBED_LINKS`. **^1^**

**^1^** 如果要滿足此要求，模組設置將被重置.

## 啟用本模組的步驟 {#steps-to-enable-the-module}

### 步驟 1: 啟用模組 {#step-1-enable-the-module}

如果要 啟用模組 ，您必須執行以下指令：/welcomes enable `module:Welcome message`.

**範例**: /welcomes enable `module:Welcome message`.

## 停用本模組的步驟 {#steps-to-disable-the-module}

### 步驟 1: 停用模組 {#step-1-disable-the-module}

如果要 停用模組 ，您必須執行以下指令：/welcomes disable `module:Welcome message`.

**範例**: /welcomes disable `module:Welcome message`.

## 設定歡迎訊息發佈頻道的步驟 {#steps-to-set-the-welcomes-channel}

### 步驟 1: 設定歡迎訊息發佈頻道 {#step-1-set-the-welcomes-channel}

如果要 設定歡迎訊息發佈頻道 ，您必須執行以下指令：/welcomes channel `channel:<#頻道/頻道 ID>`.

> 當您在打指令時，請勿包含 `<>`.

**範例**: /welcomes channel `channel:#welcomes`.

## 設定歡迎訊息的步驟 {#steps-to-set-the-welcome-message}

### 步驟 1: 設定歡迎訊息 {#step-1-set-the-welcome-message}

如果要 設定歡迎訊息發佈頻道 ，您必須執行以下指令：/welcomes message.

> You'll have **1 分** to perform this action.

**範例**: /welcomes message.

> 你可以在歡迎訊息裡添加變數，點擊 **[這個連結](welcomes/variables.md)** 來查看 Filo 支援的變數.

> ``md
> Welcome {{@user}} to the server **{{server.name}}**! 😉
> Thanks to you we are **{{server.members}}** total members! 🎉
> ``
> **訊息程式碼**
>
> Welcome @DiscordUser to the server **Awesome Server**! 😉
> Thanks to you we are **123,456** total members! 🎉
>
> **訊息結果**

## 設定訊息類型的步驟 {#steps-to-set-the-message-type}

### 步驟 1: 設定訊息類型 {#step-1-set-the-message-type}

如果要 設定訊息類型 ，您必須執行以下指令：/welcomes type `type:<Normal/Embed>`.

> 當您在打指令時，請勿包含 `<>`.

**範例**: /welcomes type `type:Embed`.

> 如果使用者關閉嵌入內容，他將看不到訊息.

## 重置模組的步驟 {#steps-to-reset-module-settings}

### 步驟 1: 重置模組 {#step-1-reset-the-module-settings}

如果要 重置模組 ，您必須執行以下指令：/welcomes reset.

**範例**: /welcomes reset.

> 你必須謹慎考慮此操作。如果重置，您將無法恢復之前的設定.
