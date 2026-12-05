# Reports

本指南介紹 Filo 的舊版本。

## 關於本模組 {#about-the-module}

This module will allow users to report the bad behavior of other users of the server.

> 我們強烈建議你使用本模組來管理社群.

## Getting Started {#getting-started}

在繼續之前，您必須考慮一系列可能影響您執行的任何操作因素:

- Filo 需要以下進階權限: `VIEW_CHANNEL` 和 `MANAGE_WEBHOOKS`.

- Filo 需要要此項基礎權限: `VIEW_CHANNEL`.

- 在執行本主題的指令前，你需要此項權限： `ADMINISTRATOR`.

## 常見錯誤 {#module-exceptions}

如果在使用本模組時，如果你沒有開啟下列敘述，你將會得到錯誤:

- 如果 Webhook 被刪除. **^1^**

- 如果 Webhook 已經跟其它模組共用 (e.g. logging). **^2^**

**^1^** 如果要滿足此要求，模組設置將被重置.

**^2^** 如果滿足此要求或以下要求，則該模組將無法工作.

## 啟用本模組的步驟 {#steps-to-enable-the-module}

### 步驟 1: 啟用模組 {#step-1-enable-the-module}

如果要 啟用模組 ，您必須執行以下指令：/reports enable.

**範例**: /reports enable.

## 停用本模組的步驟 {#steps-to-disable-the-module}

### 步驟 1: 停用模組 {#step-1-disable-the-module}

如果要 停用模組 ，您必須執行以下指令：/reports disable.

**範例**: /reports disable.

## 如何設定舉報頻道 {#steps-to-set-the-reports-channel}

### 步驟 1: 設定舉報頻道 {#step-1-set-the-reports-channel}

如果要 設定舉報頻道 ，您必須執行以下指令：/reports channel `channel:<#頻道/頻道 ID>`.

> 當您在打指令時，請勿包含 `<>`.

**範例**: /reports channel `channel:#reports`.

> Filo 需要以下進階權限: `VIEW_CHANNEL` 和 `MANAGE_WEBHOOKS`.

> 您設定的頻道需要是不公開且伺服器管理員可以看到的.

## 重置模組的步驟 {#steps-to-reset-module-settings}

### 步驟 1: 重置模組 {#step-1-reset-the-module-settings}

如果要 重置模組 ，您必須執行以下指令：/reports reset.

**範例**: /reports reset.

> 你必須謹慎考慮此操作。如果重置，您將無法恢復之前的設定.
