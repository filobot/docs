# 疑難排解

瞭解 Filo 錯誤訊息的意思和解決方法。

## 發生錯誤 {#something-went-wrong}

這則一般訊息可能有兩種原因。

```discord-message
channel: staff
messages:
  - by: User
    command: /ban
    embed:
      color: error
      title: 🚨 Something went wrong while trying to execute that action
      text: "**[Contact us](#)** for further instructions on what happened."
    buttons:
      - label: Contact us
        style: link
```

- **Filo 缺少某些條件**：最常見的是缺少權限，或身分組位置不正確。[檢查身分組和權限](../essentials/permissions.md)，然後再試一次。
- **Filo 或 Discord 發生問題**：如果權限正確，請選擇 **Contact us**（聯絡我們），告訴支援團隊你使用了哪個指令以及時間。如果訊息包含 ID，也請一併複製。

## 模組未啟用 {#module-disabled}

該指令需要一個尚未啟用的模組。訊息會列出模組名稱和啟用它的指令。

```discord-message
channel: staff
messages:
  - by: User
    command: /welcomes channel
    embed:
      color: error
      text: |
        🛑 The **welcomes** module needs to be enabled before.

        **TIP**: Enable this module by executing this command: **/welcomes enable** `module: Welcome message`.
```

## 模組已啟用但沒有作用 {#module-does-nothing}

請依序檢查以下項目：

1. 執行模組的 `view` 指令，確認狀態和頻道。如果模組的頻道或 Webhook 消失，Filo 可能會停用該模組。
2. [檢查 Filo 在頻道中的權限](../essentials/permissions.md#channel-access)。
3. [檢查身分組順序](../essentials/permissions.md#role-order)。如果成員最高的身分組與 Filo 同級或更高，Filo 就無法對其採取行動。
4. 使用沒有團隊身分組的帳號測試。[過濾器會忽略管理員和已排除的身分組](../moderation/message-filters.md#exceptions)。

## 你無法執行指令 {#missing-permission}

訊息會列出你需要的權限。請管理員將它給予你的其中一個身分組，可以是 Discord 權限，也可以是 [Filo 權限](filo-permissions.md)。

如果訊息表示管理員已停用該指令，代表有人在 `/setup` 中將它關閉。[管理指令使用權](commands.md#access)

## 你無法對成員採取行動 {#member-out-of-reach}

你最高的身分組必須高於該成員最高的身分組。有些成員永遠無法處分，例如伺服器擁有者、管理員，以及具有 **EVADE_SANCTIONS** 的人。[誰可以處分誰](../moderation/sanctions.md#who)

## 設定選單停止運作 {#setup-expired}

選單會維持 14 分鐘，而且開啟新的選單會關閉先前的選單。請再次執行 `/setup`。

## API 沒有回應 {#api-error}

有些指令會從其他服務取得資料，例如遊戲統計資料和天氣。請等待幾分鐘後再試一次。

## Filo 完全沒有回應 {#no-answer}

1. 查看 [Filo 的狀態](https://status.filo.gg)。
2. 在頻道中輸入 `/`。如果沒有出現 Filo 的指令，請確認你在該頻道具有 **使用應用程式命令** 權限。
3. 開啟 **伺服器設定 → 整合 → Filo**，確認沒有人限制該指令或頻道。
4. 如果指令在任何頻道都沒有出現，請[重新邀請 Filo](https://filo.gg/invite)。你不需要先將它移除。

## 仍然需要協助 {#support}

加入 [Filo 的 Discord 伺服器](https://filo.gg/discord)，說明你做了什麼、預期的結果，以及實際發生的情況。如果有錯誤畫面的截圖，請一併附上。

[Filo Wiki 的常見錯誤（英文）](https://wiki.filobot.xyz/en/topics/errors)
