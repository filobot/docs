# 禁言身分組

建立 `/mute`、`/tempmute` 和訊息過濾器給予成員的身分組，讓他們暫時無法發言。

## 讓 Filo 建立身分組 {#create}

給予 Filo **管理身分組** 和 **管理頻道** 權限，然後執行這個指令，不需填寫任何選項：

```discord
/core roles muted
```

Filo 會建立名為 **Muted** 的身分組，並在每個頻道中禁止發言，速度約為每秒一個頻道。如果伺服器有很多頻道，請等待幾分鐘再使用。

```discord-message
channel: staff
messages:
  - by: User
    command: /core roles muted
    embed:
      color: main
      text: ✅ You have successfully set the **Muted** role.
```

## 使用你自己的身分組 {#existing}

如果你已經有這樣的身分組，請直接選擇它。Filo 會保留它原本的頻道權限。

```discord
/core roles muted role: @禁言
```

請將該身分組放在 Filo 最高的身分組之下，讓 Filo 可以指派它。

## 檢查身分組 {#check}

1. 將身分組給予一個沒有其他身分組的測試帳號。
2. 嘗試在公開頻道、討論串和語音頻道中發言。
3. 如果該帳號可以發言，請確認是否有其他身分組在該頻道允許發言。

Filo 也會將禁言身分組套用到你之後建立的文字、公告、語音和舞台頻道。它在這些頻道需要 **檢視頻道**、**管理身分組** 和 **管理頻道** 權限。

> [!WARN]
> Filo 不會將身分組加入你之後建立的論壇。請自行拒絕禁言身分組的 **在貼文中傳送訊息** 和 **建立貼文** 權限。

## 使用禁言身分組還是 Timeout？ {#timeout}

[Timeout](sanctions.md#choose) 不需要身分組，最長 28 天。如果要執行沒有結束日期的禁言，或讓遭到禁言的成員在某個頻道發言，例如申訴頻道，請使用禁言身分組。

> 成員離開後再回來會失去身分組。[啟用規避禁言模組](mute-evasion.md)，在發生這種情況時採取行動。

[Filo Wiki 的禁言身分組（英文）](https://wiki.filobot.xyz/en/modules/guild/muted)
