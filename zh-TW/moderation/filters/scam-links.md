# 詐騙連結

在伺服器中有人開啟之前，阻擋連往網路釣魚和詐騙網站的連結。

## 啟用過濾器 {#enable}

```discord
/anti-scam-links enable
```

Filo 會將每個連結與已知詐騙網域的清單比對。清單會自動更新，因此你不需要加入任何內容。

```discord-message
channel: general
messages:
  - author: Zed
    text: "免費送 Nitro 給大家，在這裡領取： free-nitro.example"
  - embed:
      color: warn
      text: ✅ **[Zed](#)** (123456789012345678) has been warned from the guild.
      fields:
        - name: Case ID
          value: "#12"
        - name: Reason
          value: The message you have sent contains a scam link.
```

## 選擇更嚴厲的動作 {#action}

張貼詐騙連結的帳號通常是遭到盜用。**Softban** 會移除該帳號和它的近期訊息，而擁有者在取回帳號後可以再次加入。

```discord
/anti-scam-links action action: Softban
```

## 例外 {#exceptions}

使用 `/anti-scam-links channel` 和 `/anti-scam-links role` 排除頻道或身分組。例如，可以排除團隊用來檢查詐騙內容的私人頻道。[例外的運作方式](../message-filters.md#exceptions)

> [!IMPORTANT]
> 沒有任何清單能包含所有詐騙。請提醒成員在登入前檢查連結，並[開放檢舉](../reports.md)，讓他們可以回報新的詐騙。

[Filo Wiki 的 Anti Scam Links（英文）](https://wiki.filobot.xyz/en/modules/anti-scam-links)
