# 重複文字

阻擋以相同詞語不斷填滿聊天室的訊息。

## 啟用過濾器 {#enable}

```discord
/anti-repeated-text enable
```

Filo 會檢查超過 7 個詞語的訊息，並在重複內容超過文字的 85% 時採取行動。你不需要設定上限。Filo 以空格區分詞語，因此沒有空格的中文訊息不會觸發這個過濾器。

```discord-message
channel: general
messages:
  - author: Zed
    text: buy now buy now buy now buy now buy now buy now buy now buy now
  - embed:
      color: warn
      text: ✅ **[Zed](#)** (123456789012345678) has been warned from the guild.
      fields:
        - name: Case ID
          value: "#14"
        - name: Reason
          value: The message you have sent contains repeated text.
```

這個過濾器一次只讀取一則訊息。如果有人多次傳送相同的訊息，請使用[洗版過濾器](spam.md)。

## 例外 {#exceptions}

使用 `/anti-repeated-text channel` 和 `/anti-repeated-text role` 排除頻道或身分組，例如成員會重複詞語的遊戲頻道。[例外和動作的運作方式](../message-filters.md#exceptions)

[Filo Wiki 的 Anti Repeated Text（英文）](https://wiki.filobot.xyz/en/modules/anti-repeated-text)
