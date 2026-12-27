# 離開訊息

在成員離開你的伺服器時發布訊息。

## 設定離開訊息頻道 {#channel}

1. 執行 `/farewells enable`。
2. 使用 `/farewells channel` 選擇一個文字頻道。Filo 在該頻道需要 **檢視頻道** 和 **發送訊息** 權限。
3. 使用 `/farewells type` 選擇一般訊息或嵌入訊息。如果使用嵌入訊息，也請給予 Filo **嵌入連結** 權限。

這是預設的英文訊息：

```discord-message
channel: 再見
messages:
  - text: |
      Goodbye **Zed**! 😧
      We look forward to your return in **Night Owls**. 👋
```

## 撰寫訊息 {#message}

執行 `/farewells message`，然後在兩分鐘內於同一個頻道傳送你的文字。長度必須介於 10 到 2,048 個字元。

```text
{{user.name}} 離開了 {{server.name}}。我們現在有 {{server.members}} 位成員。
```

> [!TIP]
> 在離開訊息中請使用 `{{user.name}}` 或 `{{user.tag}}`。提及已離開的人時，可能會顯示數字而不是名稱。

[查看所有訊息變數](message-variables.md)

## 檢查或復原設定 {#review}

執行 `/farewells view` 檢查設定，執行 `/farewells disable` 暫停訊息，執行 `/farewells reset` 刪除設定。

> 成員遭到踢出或停權時，也會出現離開訊息。若要知道某人離開的原因，請[在日誌中記錄處分](../moderation/audit-logging.md#events)。

[Filo Wiki 的離開訊息（英文）](https://wiki.filobot.xyz/en/modules/farewells)
