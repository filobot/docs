# Member Counter Nickname

本指南介紹 Filo 的舊版本。

## 關於本模組 {#about-the-module}

本模組可以把 Filo 的名稱更改為成員數量.

## Getting Started {#getting-started}

在繼續之前，您必須考慮一系列可能影響您執行的任何操作因素:

- Filo 需要要此項進階權限： `CHANGE_NICKNAME`.

- Filo 需要要此項基礎權限: `VIEW_CHANNEL`.

- 在執行本主題的指令前，你需要此項權限： `ADMINISTRATOR`.

## 常見錯誤 {#module-exceptions}

如果在使用本模組時，如果你沒有開啟下列敘述，你將會得到錯誤:

- 如果 Filo 沒有此項權限： `CHANGE_NICKNAME`. **^1^**

**^1^** 如果要滿足此要求，模組設置將被重置.

## 啟用本模組的步驟 {#steps-to-enable-the-module}

### 步驟 1: 啟用模組 {#step-1-enable-the-module}

如果要 啟用模組 ，您必須執行以下指令：/member-counter enable `module:Member counter nickname`.

**範例**: /member-counter enable `module:Member counter nickname`.

## 停用本模組的步驟 {#steps-to-disable-the-module}

### 步驟 1: 停用模組 {#step-1-disable-the-module}

如果要 停用模組 ，您必須執行以下指令：/member-counter disable `module:Member counter nickname`.

**範例**: /member-counter disable `module:Member counter nickname`.

## 設定暱稱的步驟 {#steps-to-set-the-nickname}

### 步驟 1: 把 Filo 的名稱更改為成員數量 {#step-1-set-the-nickname}

如果要 把 filo 的名稱更改為成員數量 ，您必須執行以下指令：/member-counter nickname `nickname:<名稱 {{members}}>`.

> 當您在打指令時，請勿包含 `<>`.

> 頻道名稱必須小於 **32 個字**，而且需要包含 `{{members}}` 在您的新名稱內.

**範例**: /member-counter nickname `nickname:👥 Members: {{members}}`.

## 重置模組的步驟 {#steps-to-reset-module-settings}

### 步驟 1: 重置模組 {#step-1-reset-the-module-settings}

如果要 重置模組 ，您必須執行以下指令：/member-counter reset.

**範例**: /member-counter reset.

> 你必須謹慎考慮此操作。如果重置，您將無法恢復之前的設定.
