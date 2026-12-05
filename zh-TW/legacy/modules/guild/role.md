# Setup a Role

本指南介紹 Filo 的舊版本。

## 關於本模組 {#about-the-module}

該模組將允許您在 Filo 中配置身分組的屬性和權限.

## Getting Started {#getting-started}

在繼續之前，您必須考慮一系列可能影響您執行的任何操作因素:

- Filo 需要要此項基礎權限: `VIEW_CHANNEL`.

- 在執行本主題的指令前，你需要此項權限： `ADMINISTRATOR`.

## 配置身分組權限的步驟 {#steps-to-configure-role-permissions}

配置身分組的權限將可以使您更靈活地在您的伺服器上授予特定身分組權限.

### 設定數字位域權限的步驟 {#steps-to-set-the-permissions-bitfield-to-a-role}

### 步驟 1: 為身分組設定特定的權限 {#step-1-set-the-permissions-bitfield-to-a-role}

如果要 為身分組設定特定的權限 ，您必須執行以下指令：/core roles permissions `role:<@身分組/身分組 ID>` `permission:<數字位域>`.

> 當您在打指令時，請勿包含 `<>`.

> **[點擊這裡](https://filobot.xyz/calculator)**以查看 Filo 的權限計算機.

**範例**: /core roles permissions `role:@Moderators` `permission:147443`.

> **[點擊這裡](role/preset-packages.md)**以查看預設的權限.

## 重置模組的步驟 {#steps-to-reset-module-settings}

### 步驟 1: 重置模組 {#step-1-reset-the-module-settings}

如果要 重置模組 ，您必須執行以下指令：/core roles reset.

**範例**: /core roles reset.

> 你必須謹慎考慮此操作。如果重置，您將無法恢復之前的設定.
