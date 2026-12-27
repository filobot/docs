# 審核日誌

將選定的伺服器事件傳送到文字頻道，讓管理團隊掌握變更。

## 啟用日誌 {#enable}

為日誌建立一個文字頻道，並在該頻道給予 Filo **管理 Webhook** 權限。Filo 使用 Webhook 傳送紀錄。請為成員和訊息檢舉保留另一個頻道。

```discord
/logging enable
```

## 選擇事件和目標頻道 {#events}

1. 執行 `/logging events`，選擇 **Enable**（啟用），並選擇事件類別。你可以只記錄單一事件，例如頻道更新。
2. 執行 `/logging channel`，選擇目標文字頻道，再選擇哪些事件要傳送到那裡。
3. 使用 `/logging view` 檢查每個已啟用事件的狀態和目標頻道。

每個選單會等待你的回應 60 秒。

```discord-message
channel: staff
messages:
  - by: User
    command: /logging events
    embed:
      color: main
      text: ✅ You have enabled all **message** events.
  - by: User
    command: /logging channel
    embed:
      color: main
      text: ✅ You have set the **[#訊息日誌](#)** channel for all **message** events.
```

## 選擇要記錄的內容 {#categories}

| 類別 | 事件 |
| --- | --- |
| Channel（頻道） | 建立、變更或刪除頻道、討論串和舞台，以及建立或刪除邀請 |
| Emoji（表情符號） | 建立、變更或刪除表情符號 |
| Member（成員） | 成員加入、變更或離開 |
| Message（訊息） | 編輯、刪除或批次清除訊息 |
| Role（身分組） | 建立、變更或刪除身分組 |
| Sanction（處分） | 停權、解除停權，以及建立、變更或刪除案件 |

> [!TIP]
> 在活躍的伺服器中，訊息事件很快就會填滿頻道。請將它們傳送到專用頻道，讓團隊仍然能找到處分和身分組變更。

## 確認送達 {#delivery}

如果你啟用了頻道更新事件，請重新命名一個測試頻道，並在日誌中尋找該筆紀錄。如果沒有出現，請確認事件已啟用、已設定目標頻道，而且該頻道中仍有 Filo 的 Webhook。

- 如果有人刪除 Webhook，Filo 會停用使用它的事件。請使用 `/logging channel` 重新選擇頻道。
- 一個頻道最多可以有 10 個 Webhook。如果已滿，請刪除不再使用的 Webhook，或選擇其他頻道。

> [!IMPORTANT]
> 日誌可能包含已刪除的訊息。請只讓有需要的人存取。

[Filo Wiki 的日誌（英文）](https://wiki.filobot.xyz/en/modules/logging)
