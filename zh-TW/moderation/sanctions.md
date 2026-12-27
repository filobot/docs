# 處分和案件

警告、禁言、踢出成員或將其停權，並查詢先前的紀錄。

## 選擇處分 {#choose}

| 指令 | 功能 | 何時結束 |
| --- | --- | --- |
| `/warn` | 記錄一次警告。 | 有人移除時 |
| `/timeout` | 使用 Discord 內建的 Timeout，成員可以閱讀但無法參與。 | 最長 28 天後 |
| `/tempmute` | 在一段時間內給予禁言身分組。 | 最長 31 天後 |
| `/mute` | 給予禁言身分組。 | 有人移除時 |
| `/kick` | 將成員移出伺服器，對方可以再次加入。 | 立即 |
| `/softban` | 將成員移出伺服器並刪除其近期訊息。對方可以再次加入。 | 立即 |
| `/tempban` | 在一段時間內將使用者停權。 | 最長 31 天後 |
| `/ban` | 將使用者停權，即使對方不在伺服器中。 | 有人移除時 |

`/mute` 和 `/tempmute` 需要[禁言身分組](muted-role.md)。Timeout 則不需要。

## 處分成員 {#sanction}

填寫原因。如果是限時處分，也要填寫時間。時間由數字和字母組成，例如 `30m`、`12h` 或 `7d`。

```discord
/tempmute user: @Zed time: 1h reason: 在 #general 洗版
```

Filo 會確認處分，並給予案件編號。

```discord-message
channel: staff
messages:
  - by: User
    command: /warn
    embed:
      color: warn
      text: ✅ You have warned **[Zed](#)** (123456789012345678) successfully.
      fields:
        - name: Case ID
          value: "#15"
        - name: Reason
          value: 張貼廣告
```

成員也會收到私人訊息。加入 `silent: Yes` 可以略過通知。[私人訊息通知](dm-notifications.md)

你也可以開啟成員或訊息的選單，選擇 **應用程式**。其中的 Filo 動作涵蓋相同的處分。

## 刪除近期訊息 {#message-history}

`/ban`、`/tempban` 和 `/softban` 可以使用 `message-history`，選擇 Discord 要刪除使用者多久以內的訊息。如果沒有填寫，會刪除最近 7 天的訊息。

## 移除處分 {#remove}

| 要移除的處分 | 使用 |
| --- | --- |
| 警告 | `/unwarn`，並使用 `case` 選擇要移除哪一個 |
| 禁言 | `/unmute` |
| Timeout | `/untimeout` |
| 停權 | `/unban` |

限時處分時間結束後，Filo 會自動移除。如果有人不是透過 Filo 執行禁言、Timeout 或停權，就沒有可以結案的案件。加入 `force: Yes` 即可直接移除。

## 查詢成員紀錄 {#history}

執行 `/history` 查看使用者受到的所有處分。使用案件編號閱讀或更正其中一項：

```discord
/case info case: 15
/case set case: 15 reason: 在 #general 宣傳其他伺服器
```

具有 **管理身分組** 權限或 Filo 的 **MANAGE_CASES** 權限時，可以更正任何案件。具有 **EDIT_CASES** 時，可以更正自己建立的案件。原因最多 512 個字元。

## 誰可以處分誰？ {#who}

每個指令都需要一項 Discord 權限，或 [Filo 權限](../reference/filo-permissions.md)中對應的權限。

| 指令 | Discord 權限 |
| --- | --- |
| `/warn`、`/mute`、`/tempmute`、`/case` 和 `/history` | **管理身分組** |
| `/timeout` | **禁言成員**（Timeout Members） |
| `/kick` | **踢出成員** |
| `/ban`、`/tempban` 和 `/softban` | **對成員停權** |

你無法處分自己、機器人、伺服器擁有者，或具有 **管理員**、**管理伺服器** 或 **EVADE_SANCTIONS** 權限的成員。該成員最高的身分組必須低於你和 Filo 的最高身分組。

> [!TIP]
> 讓 Filo 為你逐步加重處分。使用[自動管理](auto-moderation.md)後，多次警告可以變成禁言或停權。
