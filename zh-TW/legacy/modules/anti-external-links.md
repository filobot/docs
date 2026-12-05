# Anti External Links

本指南介紹 Filo 的舊版本。

## 關於本模組 {#about-the-module}

This module will sanction those users who send some type of link in their message.

> 我們強烈建議你使用本模組來管理社群.

> 所有 Discord 的連結將會繞過這個模組.

## Getting Started {#getting-started}

在繼續之前，您必須考慮一系列可能影響您執行的任何操作因素:

- Filo 需要以下進階權限: `VIEW_CHANNEL`, `SEND_MESSAGES`, `EMBED_LINKS` 和 `MANAGE_MESSAGES`.

- 在執行本主題的指令前，你需要此項權限： `ADMINISTRATOR`.

## 常見錯誤 {#module-exceptions}

如果在使用本模組時，如果你沒有開啟下列敘述，你將會得到錯誤:

- 如果 Filo 沒有以下權限： `VIEW_CHANNEL`, `SEND_MESSAGES`, `EMBED_LINKS` 和 `MANAGE_MESSAGES`. **^1^**

- 如果使用者沒有這個權限： `ADMINISTRATOR`. **^2^**

- 如果使用者沒有這個權限： `MANAGE_GUILD`. **^2^**

- 如果使用者沒有這個權限： `EVADE_SANCTIONS`. **^2^**

- 如果 Filo 的身分組位階低於這個使用者. **^2^**

- 如果 Filo 的身分組位階等於這個使用者. **^2^**

**^1^** 如果要滿足此要求，模組設置將被重置.

**^2^** 如果滿足此要求或以下要求，則該模組將無法工作.

## 啟用本模組的步驟 {#steps-to-enable-the-module}

### 步驟 1: 啟用模組 {#step-1-enable-the-module}

如果要 啟用模組 ，您必須執行以下指令：/anti-external-links enable.

**範例**: /anti-external-links enable.

> 這個模組可以補充 **[Auto Moderation](auto-moderation.md)**.

## 停用本模組的步驟 {#steps-to-disable-the-module}

### 步驟 1: 停用模組 {#step-1-disable-the-module}

如果要 停用模組 ，您必須執行以下指令：/anti-external-links disable.

**範例**: /anti-external-links disable.

## 加入指定 URL 的步驟 {#steps-to-add-a-url-to-the-allowed-list}

### 將子網域添加到允許清單的步驟 {#steps-to-add-a-subdomain-to-the-allowed-list}

#### 步驟 1: 添加子網域到允許清單 {#step-1-add-a-subdomain-to-the-allowed-list}

如果要 添加子網域到允許清單 ，您必須執行以下指令：/anti-external-links link `action:Add` `link:<URL>`.

> 當您在打指令時，請勿包含 `<>`.

> URL 必須啟用 **HTTPS** 協議，否則 URL 將無法添加至允許列表.

**範例**: /anti-external-links link `action:Add` `link:https://wiki.filobot.xyz`.

> 您可以透過用星號替換子網域，來指定所有子網域.
> **範例**: https://*.filobot.xyz.

> 如本文所述，您可以通過將子網域和路徑替換為星號使其子域的所有鏈接都有效.
> **範例**: https://*.filobot.xyz/*.

### 將網域添加到允許清單的步驟 {#steps-to-add-a-domain-to-the-allowed-list}

#### 步驟 1: 添加網域到允許清單 {#step-1-add-a-domain-to-the-allowed-list}

如果要 添加網域到允許清單 ，您必須執行以下指令：/anti-external-links link `action:Add` `link:<URL>`.

> 當您在打指令時，請勿包含 `<>`.

> URL 必須啟用 **HTTPS** 協議，否則 URL 將無法添加至允許列表.

**範例**: /anti-external-links link `action:Add` `link:https://filobot.xyz`.

> 如本文所述，您可以通過將子網域和路徑替換為星號使其子域的所有鏈接都有效.
> **範例**: https://*.filobot.xyz/*.

### 將路徑添加到允許清單的步驟 {#steps-to-add-a-path-to-the-allowed-list}

#### 步驟 1: 添加路徑到允許清單 {#step-1-add-a-path-to-the-allowed-list}

如果要 添加路徑到允許清單 ，您必須執行以下指令：/anti-external-links link `action:Add` `link:<URL>`.

> 當您在打指令時，請勿包含 `<>`.

> URL 必須啟用 **HTTPS** 協議，否則 URL 將無法添加至允許列表.

**範例**: /anti-external-links link `action:Add` `link:https://wiki.filobot.xyz/en/home`.

> 您可以透過用星號替換路徑，來指定所有的路徑.
> **範例**: https://filobot.xyz/*.

> 如本文所述，您可以通過將子網域和路徑替換為星號使其子域的所有鏈接都有效.
> **範例**: https://*.filobot.xyz/*.

### 從允許清單中移除 URL 的步驟 {#steps-to-remove-a-url-from-the-allowed-list}

#### 步驟 1: 移除允許清單中的 URL {#step-1-remove-a-url-from-the-allowed-list}

如果要 移除允許清單中的 url ，您必須執行以下指令：/anti-external-links link `action:Remove` `link:<URL>`.

> 當您在打指令時，請勿包含 `<>`.

> URL 必須啟用 **HTTPS** 協議，否則 URL 將無法添加至允許列表.

**範例**: /anti-external-links link `action:Remove` `link:https://filobot.xyz`.

## Steps to enable bypassing of Filo links {#steps-to-enable-bypassing-of-filo-links}

### 步驟 1: Enable bypassing of Filo links {#step-1-enable-bypassing-of-filo-links}

如果要 enable bypassing of filo links ，您必須執行以下指令：/anti-external-links filo `action:Enable`.

**範例**: /anti-external-links filo `action:Enable`.

## Steps to disable bypassing of Filo links {#steps-to-disable-bypassing-of-filo-links}

### 步驟 1: Disable bypassing of Filo links {#step-1-disable-bypassing-of-filo-links}

如果要 disable bypassing of filo links ，您必須執行以下指令：/anti-external-links filo `action:Disable`.

**範例**: /anti-external-links filo `action:Disable`.

## Steps to enable bypassing of Discord links {#steps-to-enable-bypassing-of-discord-links}

### 步驟 1: Enable bypassing of Discord links {#step-1-enable-bypassing-of-discord-links}

如果要 enable bypassing of discord links ，您必須執行以下指令：/anti-external-links discord `action:Enable`.

**範例**: /anti-external-links discord `action:Enable`.

## Steps to disable bypassing of Discord links {#steps-to-disable-bypassing-of-discord-links}

### 步驟 1: Disable bypassing of Discord links {#step-1-disable-bypassing-of-discord-links}

如果要 disable bypassing of discord links ，您必須執行以下指令：/anti-external-links discord `action:Disable`.

**範例**: /anti-external-links discord `action:Disable`.

## Steps to set a sanction {#steps-to-set-a-sanction}

### 步驟 1: Set a sanction {#step-1-set-a-sanction}

如果要 set a sanction ，您必須執行以下指令：/anti-external-links action `action:<動作>`.

> 當您在打指令時，請勿包含 `<>`.

> 你可以點擊 **[這個連結](actions-list.md)** 來查看 Filo 支援的處罰.

**範例**: /anti-external-links action `action:Temporarily mute the user` `time:1h`.

## 新增例外頻道的步驟 {#steps-to-add-a-channel-to-the-allowed-list}

### 步驟 1: 新增一個例外的頻道 {#step-1-add-a-channel-to-the-allowed-list}

如果要 新增一個例外的頻道 ，您必須執行以下指令：/anti-external-links channel `action:Add` `channel:<#頻道/頻道 ID>`.

> 當您在打指令時，請勿包含 `<>`.

**範例**: /anti-external-links channel `action:Add` `channel:#spam-allowed`.

> If you add a channel to the allow list, this module will not work on that channel.

## 移除例外頻道的步驟 {#steps-to-remove-a-channel-to-the-allowed-list}

### 步驟 1: 移除例外頻道 {#step-1-remove-a-channel-to-the-allowed-list}

如果要 移除例外頻道 ，您必須執行以下指令：/anti-external-links channel `action:Remove` `channel:<#頻道/頻道 ID>`.

> 當您在打指令時，請勿包含 `<>`.

**範例**: /anti-external-links channel `action:Remove` `channel:#general`.

> If you remove a channel from the allowed list, this module will work on that channel.

## 新增例外身分組的步驟 {#steps-to-add-a-role-to-the-allowed-list}

### 步驟 1: 新增例外身分組 {#step-1-add-a-role-to-the-allowed-list}

如果要 新增例外身分組 ，您必須執行以下指令：/anti-external-links role `action:Add` `role:<@身分組/身分組 ID>`.

> 當您在打指令時，請勿包含 `<>`.

**範例**: /anti-external-links role `action:Add` `role:@Moderators`.

> If you add a role to the allowed list, anyone who has this role will be exempt from the operation of this module.

## 移除例外身分組的步驟 {#steps-to-remove-a-role-to-the-allowed-list}

### 步驟 1: 移除例外身分組 {#step-1-remove-a-role-to-the-allowed-list}

如果要 移除例外身分組 ，您必須執行以下指令：/anti-external-links role `action:Remove` `role:<@身分組/身分組 ID>`.

> 當您在打指令時，請勿包含 `<>`.

**範例**: /anti-external-links role `action:Remove` `role:@Moderators`.

> If you remove a role from the allowed list, anyone who has this role will no longer be exempt from the operation of this module.

## 重置模組的步驟 {#steps-to-reset-module-settings}

### 步驟 1: 重置模組 {#step-1-reset-the-module-settings}

如果要 重置模組 ，您必須執行以下指令：/anti-external-links reset.

**範例**: /anti-external-links reset.

> 你必須謹慎考慮此操作。如果重置，您將無法恢復之前的設定.
