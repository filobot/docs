# Muted Role

本指南介紹 Filo 的舊版本。

## 關於本模組 {#about-the-module}

本模組可以將成員禁言 (需先設定禁言身分組).

## Getting Started {#getting-started}

在繼續之前，您必須考慮一系列可能影響您執行的任何操作因素:

- Filo 需要要此項基礎權限: `VIEW_CHANNEL`.

- 在執行本主題的指令前，你需要此項權限： `ADMINISTRATOR`.

## 禁言身分組的步驟 {#steps-to-create-the-muted-role}

### 步驟 1: 建立禁言身分組 {#step-1-create-the-the-muted-role}

如果要 建立禁言身分組 ，您必須執行以下指令：/core roles muted.

**範例**: /core roles muted.

> Filo 需要以下進階權限: `VIEW_CHANNEL`, `MANAGE_CHANNELS` 和 `MANAGE_ROLES`.

## 綁定已經存在的身分組的步驟 {#steps-to-set-a-existing-muted-role}

### 步驟 1: 綁定禁言身分組 {#step-1-set-a-existing-muted-role}

如果要 綁定禁言身分組 ，您必須執行以下指令：/core roles muted `role:<@身分組/身分組 ID>`.

> 當您在打指令時，請勿包含 `<>`.

**範例**: /core roles muted `role:@Muted`.

## 重置模組的步驟 {#steps-to-reset-module-settings}

### 步驟 1: 重置模組 {#step-1-reset-the-module-settings}

如果要 重置模組 ，您必須執行以下指令：/core roles reset.

**範例**: /core roles reset.

> 你必須謹慎考慮此操作。如果重置，您將無法恢復之前的設定.
