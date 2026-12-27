# 訊息過濾器

選擇 Filo 應該阻擋哪些訊息、發送者會受到什麼處分，以及誰可以例外。

## 選擇過濾器 {#filters}

每個過濾器都是獨立的模組，有自己的指令。

| 過濾器 | 阻擋的內容 |
| --- | --- |
| [詐騙連結](filters/scam-links.md) | 連往已知網路釣魚和詐騙網站的連結 |
| [外部連結](filters/external-links.md) | 連往清單以外任何網站的連結 |
| [邀請](filters/invites.md) | 其他 Discord 伺服器的邀請 |
| [不當用語](filters/bad-words.md) | 你管理的清單中的詞語 |
| [大量提及](filters/mass-mentions.md) | 提及太多人的訊息 |
| [重複文字](filters/repeated-text.md) | 重複相同詞語的訊息 |
| [洗版](filters/spam.md) | 幾秒內傳送的大量訊息 |

Filo 會按照這張表的順序檢查訊息，並在第一個符合的項目停止，因此一則訊息不會受到兩次處分。有人編輯訊息時，Filo 也會重新檢查。

> [!TIP]
> 可以先從 **詐騙連結** 和 **洗版** 開始。它們幾乎不需要設定，也很少影響一般對話。

## 啟用過濾器 {#enable}

變更設定之前，請先啟用模組。每個過濾器的步驟都相同，只要將 `anti-spam` 換成各指南中的指令即可。

```discord-message
channel: staff
messages:
  - by: User
    command: /anti-spam enable
    embed:
      color: main
      text: |
        ✅ The **anti spam** module has been successfully enabled.

        **TIP**: Set the action by executing this command: **/anti-spam action**.
  - by: User
    command: /anti-spam action
    embed:
      color: main
      text: ✅ You have set the **temporary mute** action for the **anti spam** module.
```

## 選擇動作 {#action}

預設動作是 **Delete message & warn**（刪除訊息並警告）。使用 `action` 子指令選擇其他動作。

| 動作 | 結果 |
| --- | --- |
| Delete message | 訊息消失，成員不會受到處分。 |
| Warn | 成員收到警告，訊息會保留。 |
| Delete message & warn | 訊息消失，成員收到警告。 |
| Mute | 成員獲得禁言身分組，直到有人移除。 |
| Temporary mute | 成員在你設定的時間內獲得禁言身分組。 |
| Kick | 成員離開伺服器，可以再次加入。 |
| Softban | 成員離開伺服器，Discord 會刪除其近期訊息。可以再次加入。 |
| Temporary ban | 時間結束前，成員無法再次加入。 |
| Ban | 有人解除停權之前，成員無法再次加入。 |

限時動作需要填寫 `time`，介於 1 分鐘到 31 天。

```discord
/anti-spam action action: Temporary mute time: 1h
```

表中從 **Mute** 開始的所有動作也會刪除訊息。三種停權會刪除成員最近 7 天的訊息。若要使用任一種禁言，請先[設定禁言身分組](muted-role.md)。

> 過濾器發出的警告會計入[自動管理等級](auto-moderation.md)。你可以讓過濾器只發出警告，將更嚴厲的處分交給等級處理。

## 排除頻道和身分組 {#exceptions}

最多可以加入 100 個頻道和 100 個身分組，讓過濾器忽略它們。

```discord
/anti-invites channel action: Add channel: #合作夥伴
/anti-invites role action: Add role: @合作夥伴
```

過濾器絕不會對這些成員採取行動：

- 伺服器擁有者，以及具有 **管理員** 或 **管理伺服器** 權限的人。
- 具有 **EVADE_SANCTIONS** [Filo 權限](../reference/filo-permissions.md)的成員。
- 最高身分組與 Filo 同級或更高的成員。
- 機器人和 Webhook。

## 確認是否正常運作 {#check}

在你想保護的頻道中，Filo 需要 **檢視頻道**、**發送訊息**、**嵌入連結**、**使用外部表情符號** 和 **管理訊息** 權限。在討論串中，還需要 **管理討論串** 和 **在討論串中傳送訊息**。如果缺少其中一項，過濾器在該處不會運作，也不會顯示錯誤。

請使用沒有團隊身分組的帳號測試，因為上述例外也適用於你。

| 指令 | 功能 |
| --- | --- |
| `/anti-spam view` | 顯示狀態、動作和例外。 |
| `/anti-spam disable` | 暫停過濾器，並保留設定。 |
| `/anti-spam reset` | 在你確認後刪除設定。 |

[Filo Wiki 的動作清單（英文）](https://wiki.filobot.xyz/en/modules/actions-list)
