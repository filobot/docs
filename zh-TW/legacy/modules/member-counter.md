# Member Counter

本指南介紹 Filo 的舊版本。

## 關於本模組 {#about-the-module}

本模組可以讓您創建一個以成員數量命名的語音頻道.

## Getting Started {#getting-started}

在繼續之前，您必須考慮一系列可能影響您執行的任何操作因素:

- Filo 需要以下進階權限: `VIEW_CHANNEL` 和 `MANAGE_CHANNELS`.

- Filo 需要要此項基礎權限: `VIEW_CHANNEL`.

- 在執行本主題的指令前，你需要此項權限： `ADMINISTRATOR`.

## 啟用本模組的步驟 {#steps-to-enable-the-module}

### 步驟 1: 啟用模組 {#step-1-enable-the-module}

如果要 啟用模組 ，您必須執行以下指令：/member-counter enable `module:Member counter channel`.

**範例**: /member-counter enable `module:Member counter channel`.

## 停用本模組的步驟 {#steps-to-disable-the-module}

### 步驟 1: 停用模組 {#step-1-disable-the-module}

如果要 停用模組 ，您必須執行以下指令：/member-counter disable `module:Member counter channel`.

**範例**: /member-counter disable `module:Member counter channel`.

## 創建一個以成員數量命名的語音頻道的步驟 {#steps-to-set-the-member-counter-channel}

### 步驟 1: 創建成員數頻道 {#step-1-set-the-member-counter-channel}

如果要 創建成員數頻道 ，您必須執行以下指令：/member-counter channel `channel:<頻道/頻道 ID>`.

> 當您在打指令時，請勿包含 `<>`.

**範例**: /member-counter channel `channel:123456789123456789`.

> 您選擇的頻道必須是 **語音頻道**，否則這個模組將不會正常運作.

> Filo 需要以下進階權限: `VIEW_CHANNEL` 和 `MANAGE_CHANNELS`.

## 設定成員數頻道的名字的步驟 {#steps-to-set-the-member-counter-channel-name}

### 步驟 1: 設定成員數頻道的名字 {#step-1-set-the-member-counter-channel-name}

如果要 設定成員數頻道的名字 ，您必須執行以下指令：/member-counter name `name:<名稱 {{members}}>`.

> 當您在打指令時，請勿包含 `<>`.

> 頻道名稱必須小於 **100 個字**，而且需要包含 `{{members}}` 在您的新名稱內.

**範例**: /member-counter name `name:👥 Members: {{members}}`.

## 重置模組的步驟 {#steps-to-reset-module-settings}

### 步驟 1: 重置模組 {#step-1-reset-the-module-settings}

如果要 重置模組 ，您必須執行以下指令：/member-counter reset.

**範例**: /member-counter reset.

> 你必須謹慎考慮此操作。如果重置，您將無法恢復之前的設定.
