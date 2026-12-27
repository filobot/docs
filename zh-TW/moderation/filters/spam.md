# 洗版

阻止成員在幾秒內傳送大量訊息。

## 啟用過濾器 {#enable}

```discord
/anti-spam enable
```

過濾器會在兩種情況下採取行動：

- 有人在 5 秒內傳送太多次 **相同的訊息**。預設上限是 4 次。
- 有人在 5 秒內傳送 **任何 5 則訊息**。

## 設定相同訊息的上限 {#duplicates}

如果成員很少重複傳送訊息，可以將上限降為 2 或 3。

```discord
/anti-spam duplicates threshold: 3 time: 5s
```

```discord-message
channel: staff
messages:
  - by: User
    command: /anti-spam duplicates
    embed:
      color: main
      text: ✅ You have set that only **3** messages can be sent every **5 seconds**.
```

> 指令最多接受 60 則訊息和 1 分鐘。Filo 只比較最近 5 秒內的訊息，而且任何 5 則訊息就會觸發過濾器，因此更高的數值沒有實際作用。

> [!TIP]
> 幾分鐘的 **Temporary mute**（限時禁言）能讓成員冷靜下來，又不必將其移出伺服器。[選擇動作](../message-filters.md#action)

## 例外 {#exceptions}

使用 `/anti-spam channel` 和 `/anti-spam role` 排除頻道或身分組。可以考慮排除機器人指令頻道和數數頻道，因為大家會在那裡快速傳送簡短訊息。[例外的運作方式](../message-filters.md#exceptions)

[Filo Wiki 的 Anti Spam（英文）](https://wiki.filobot.xyz/en/modules/anti-spam)
