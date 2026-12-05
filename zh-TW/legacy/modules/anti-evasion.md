# Anti Evasion

本指南介紹 Filo 的舊版本。

## 關於本模組 {#about-the-module}

This module will sanction those users who have an active sanction (mute) and have left the server.

> 我們強烈建議你使用本模組來管理社群.

## Getting Started {#getting-started}

在繼續之前，您必須考慮一系列可能影響您執行的任何操作因素:

- Filo 需要要此項進階權限： `BAN_MEMBERS`.

- 在執行本主題的指令前，你需要此項權限： `ADMINISTRATOR`.

## 常見錯誤 {#module-exceptions}

如果在使用本模組時，如果你沒有開啟下列敘述，你將會得到錯誤:

- 如果 Filo 沒有此項權限： `BAN_MEMBERS`. **^1^**

**^1^** 如果要滿足此要求，模組設置將被重置.

## 啟用本模組的步驟 {#steps-to-enable-the-module}

### 步驟 1: 啟用模組 {#step-1-enable-the-module}

如果要 啟用模組 ，您必須執行以下指令：/anti-evasion enable.

**範例**: /anti-evasion enable.

## 停用本模組的步驟 {#steps-to-disable-the-module}

### 步驟 1: 停用模組 {#step-1-disable-the-module}

如果要 停用模組 ，您必須執行以下指令：/anti-evasion disable.

**範例**: /anti-evasion disable.

## 設定要處理的原則的步驟 {#steps-to-set-a-action}

### 步驟 1: 設定原則 {#step-1-set-a-action}

如果要 設定原則 ，您必須執行以下指令：/anti-evasion action `action:<動作>`.

> 當您在打指令時，請勿包含 `<>`.

> 你可以點擊 **[這個連結](actions-list.md)** 來查看 Filo 支援的處罰.

**範例**: /anti-evasion action `action:Temporarily ban the user` `time:7d`.

## 重置模組的步驟 {#steps-to-reset-module-settings}

### 步驟 1: 重置模組 {#step-1-reset-the-module-settings}

如果要 重置模組 ，您必須執行以下指令：/anti-evasion reset.

**範例**: /anti-evasion reset.

> 你必須謹慎考慮此操作。如果重置，您將無法恢復之前的設定.
