# 處分通知

瞭解團隊處分成員時，成員會在私人訊息中收到什麼。

## 成員收到的內容 {#message}

Filo 會傳送原因和案件編號，讓成員知道發生了什麼事。

```discord-message
embed:
  color: warn
  title: ⚠️ You have been warned from the Night Owls guild!
  text: You have received this notification because you have been warned from the **Night Owls** guild.
  fields:
    - name: Responsible
      value: "**[User](#)** (234567890123456789)"
    - name: Case ID
      value: "#15"
    - name: Reason
      value: 張貼廣告
```

如果成員關閉了私人訊息或已離開伺服器，Discord 就不會送達通知。處分仍然有效。

## 略過單次通知 {#silent}

在指令中加入 `silent: Yes`：

```discord
/warn user: @Zed reason: 張貼廣告 silent: Yes
```

## 變更伺服器設定 {#setting}

通知預設為開啟。這個指令會變更整個伺服器的設定：

```discord
/core moderation dm-notifications action: Disable
```

> [!IMPORTANT]
> 正式使用這項設定前，請先用第二個帳號測試。如果仍然收到通知，請重新開啟通知，並在每個指令中使用 `silent: Yes`。

[Filo Wiki 的私人訊息通知（英文）](https://wiki.filobot.xyz/en/modules/moderation-parameters/dm-notifications)
