# 大量提及

阻擋一次提及許多人的訊息。

## 啟用過濾器 {#enable}

```discord
/anti-mass-mentions enable
```

## 設定上限 {#limit}

預設一則訊息最多可以提及 3 個人。提及第四個人時，過濾器就會採取行動。上限可以設為 2 到 60。

```discord-message
channel: staff
messages:
  - by: User
    command: /anti-mass-mentions threshold
    embed:
      color: main
      text: ✅ You have set **5** allowed mentions.
```

即使訊息多次提及同一個人，Filo 也只計算一次。機器人和作者提及自己都不計入。

> 這個過濾器計算的是人，而不是身分組。若要阻止提及 `@everyone` 和身分組，請在 Discord 的身分組設定中，移除成員的 **提及 @everyone、@here 和所有身分組** 權限。

## 例外 {#exceptions}

使用 `/anti-mass-mentions channel` 和 `/anti-mass-mentions role` 排除頻道或身分組，例如主持人需要提及所有參加者的活動頻道。[例外和動作的運作方式](../message-filters.md#exceptions)

[Filo Wiki 的 Anti Mass Mentions（英文）](https://wiki.filobot.xyz/en/modules/anti-mass-mentions)
