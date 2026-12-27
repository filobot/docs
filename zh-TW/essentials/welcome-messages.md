# 歡迎訊息

在你選擇的頻道迎接每位新成員。你也可以在他們加入時給予身分組。

## 設定歡迎頻道 {#channel}

1. 執行 `/welcomes enable`，並選擇 **Welcome message**（歡迎訊息）。
2. 使用 `/welcomes channel` 選擇一個 Filo 可以檢視並發送訊息的文字頻道。
3. 使用 `/welcomes type` 選擇一般訊息或嵌入訊息。如果使用嵌入訊息，請在目標頻道給予 Filo **嵌入連結** 權限。

從此刻起，每位新成員都會收到預設的英文訊息：

```discord-message
channel: 歡迎
messages:
  - text: |
      Welcome <@Zed> to the server **Night Owls**! 😉
      Thanks to you we are **1,284** total members! 🎉
```

## 撰寫訊息 {#message}

執行 `/welcomes message`。Filo 會在同一個頻道等待你的文字兩分鐘。訊息長度必須介於 10 到 2,048 個字元。

```discord-message
channel: staff
messages:
  - by: User
    command: /welcomes message
    embed:
      color: warning
      text: ⚠️ Waiting for you to send a message to set it in the **welcomes** module.
  - author: User
    text: "嗨，{{@user}}！歡迎來到 {{server.name}}。準備好後，歡迎向大家介紹自己。"
```

有人加入時，Filo 會替換雙大括號中的文字。使用 `{{@user}}` 提及新成員，使用 `{{server.name}}` 顯示伺服器名稱。

```text
嗨，{{@user}}！歡迎來到 {{server.name}}。準備好後，歡迎向大家介紹自己。
```

[查看所有訊息變數](../community/message-variables.md)

## 指派歡迎身分組 {#role}

再次執行 `/welcomes enable`，選擇 **Welcome role**（歡迎身分組），然後使用 `/welcomes role` 選擇身分組。給予 Filo **管理身分組** 權限，並將它的身分組放在歡迎身分組之上。請選擇由你的團隊管理的一般身分組。

機器人不會獲得歡迎身分組。如果你的伺服器要求成員先接受規則，加入時尚未接受規則的成員也不會獲得。

## 檢查或復原設定 {#review}

| 指令 | 功能 |
| --- | --- |
| `/welcomes view` | 顯示狀態、目標頻道、格式、訊息和身分組。 |
| `/welcomes disable` | 暫停訊息或身分組，並保留設定。 |
| `/welcomes reset` | 在你確認後刪除模組設定。 |

如果有成員加入卻沒有任何反應，請確認模組已啟用、頻道仍然存在，而且 Filo 可以在該頻道發送訊息。[檢查頻道權限](permissions.md#channel-access)

[Filo Wiki 的歡迎訊息（英文）](https://wiki.filobot.xyz/en/modules/welcomes)
