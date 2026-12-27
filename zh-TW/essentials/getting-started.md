# 開始使用

邀請 Filo 加入你的 Discord 伺服器，選擇它使用的語言，並啟用第一個模組。

## 邀請 Filo {#invite}

1. 使用你管理伺服器的 Discord 帳號開啟 [Filo 邀請連結](https://filo.gg/invite)。
2. 選擇伺服器並繼續。
3. 檢查 Filo 要求的權限，保留你打算使用的模組所需的權限。
4. 授權 Filo。如果 Discord 顯示驗證碼，請完成驗證。

Discord 會建立名為 **Filo** 的身分組，其中包含你保留的權限。如果你現在移除某個權限，之後可以在 **伺服器設定 → 身分組** 中授予。

> 若要邀請 Filo，你必須是伺服器擁有者，或使用具有 **管理伺服器** 或 **管理員** 權限的帳號。清單只會顯示符合條件的伺服器。

## 開啟設定選單 {#setup}

在 Filo 可以回覆的頻道中傳送這個指令。你需要 Discord 的 **管理員** 權限，或 [Filo 自己的管理員權限](../reference/filo-permissions.md)。

```discord
/setup
```

選單將模組分為兩類：

| 類別 | 模組 |
| --- | --- |
| Community（社群） | Commands（指令）、Language（語言）和 Reports（檢舉） |
| Moderation（管理） | Auto Moderation（自動管理） |

選單會維持 14 分鐘。開啟新的選單後，先前的選單就會停止運作。

> [!TIP]
> 歡迎訊息、日誌和訊息過濾器都有自己的指令，例如 `/welcomes` 和 `/anti-spam`。每份指南都會列出所需的指令。

## 選擇伺服器語言 {#language}

1. 選擇 **Community modules**（社群模組），再選擇 **Language**（語言）。
2. 開啟設定，選擇你的社群使用的語言。
3. 檢視模組設定，確認語言名稱和代碼。

Filo 目前沒有繁體中文，因此這些指南以英文顯示 Filo 的訊息和選單。[變更或重置伺服器語言](../reference/server-language.md)

## 試用第一個指令 {#first-command}

傳送 `/core help` 瀏覽指令類別，然後啟用一個模組。啟用歡迎訊息時，Filo 會這樣回覆：

```discord-message
channel: staff
messages:
  - by: User
    command: /welcomes enable
    embed:
      color: main
      text: |
        ✅ The **welcomes** module has been successfully enabled.

        **TIP**: Set the welcome channel by executing this command: **/welcomes channel**.
```

## 接下來可以做什麼 {#next-steps}

- [檢查身分組和權限](permissions.md)，讓你的團隊和 Filo 都能順利工作。
- [迎接新成員](welcome-messages.md)，傳送訊息並給予身分組。
- [過濾訊息](../moderation/message-filters.md)，阻擋洗版、詐騙和不想要的連結。
- [記錄伺服器事件](../moderation/audit-logging.md)，並傳送到私人頻道。
