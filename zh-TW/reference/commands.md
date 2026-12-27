# 指令參考

在 Discord 中找到合適的指令，並控制伺服器中可以使用哪些指令。

## 瀏覽指令清單 {#browse}

在 Discord 頻道中輸入 `/`，然後在應用程式選擇器中選擇 Filo。Discord 會顯示目前可以使用的指令。執行 `/core help` 瀏覽 Filo 的類別。

Discord 會標示指令的必填選項，並在你輸入時建議其他選項。這些指南以 `名稱: 值` 的格式撰寫每個選項，例如 `reason: Spam`。

## 常用指令 {#common}

| 指令 | 功能 |
| --- | --- |
| `/core help` | 開啟說明和指令類別。 |
| `/setup` | 開啟伺服器設定選單。 |
| `/core ping` | 檢查 Filo 是否有回應。 |
| `/core support` | 顯示取得協助的方式。 |
| `/core status` | 顯示服務狀態。 |
| `/core invite` | 提供邀請 Filo 加入其他伺服器的連結。 |

## 設定 {#settings}

每個模組都有一份說明其選項的指南。

| 指令 | 設定內容 |
| --- | --- |
| `/setup` | [語言](server-language.md)、[檢舉](../moderation/reports.md)、[自動管理](../moderation/auto-moderation.md)和[指令使用權](#access) |
| `/welcomes` | [歡迎訊息和身分組](../essentials/welcome-messages.md) |
| `/farewells` | [離開訊息](../community/farewell-messages.md) |
| `/member-counter` | [成員計數器](../community/member-counter.md) |
| `/logging` | [審核日誌](../moderation/audit-logging.md) |
| `/anti-scam-links`、`/anti-external-links`、`/anti-invites`、`/anti-bad-words`、`/anti-mass-mentions`、`/anti-repeated-text` 和 `/anti-spam` | [訊息過濾器](../moderation/message-filters.md) |
| `/anti-evasion` | [規避禁言](../moderation/mute-evasion.md) |
| `/core roles` | [禁言身分組](../moderation/muted-role.md)和 [Filo 權限](filo-permissions.md) |
| `/core moderation` | [處分通知](../moderation/dm-notifications.md) |

> 先前的指令 `/language`、`/reports`、`/commands` 和 `/auto-moderation` 現在會引導你使用 `/setup`。

## 管理 {#moderation}

| 指令 | 功能 |
| --- | --- |
| `/warn` 和 `/unwarn` | 記錄或移除警告。 |
| `/mute`、`/tempmute` 和 `/unmute` | 給予或移除禁言身分組。 |
| `/timeout` 和 `/untimeout` | 執行或移除 Discord 的 Timeout。 |
| `/kick` 和 `/softban` | 將成員移出伺服器，對方可以再次加入。 |
| `/ban`、`/tempban` 和 `/unban` | 執行或解除停權。 |
| `/history` 和 `/case` | 顯示過去的處分，並更正原因。 |
| `/report` | 將檢舉傳送給你的管理團隊。 |

[處分和案件](../moderation/sanctions.md)說明了選項和權限。

## 伺服器管理 {#management}

| 指令 | 功能 |
| --- | --- |
| `/role add` 和 `/role remove` | 給予成員身分組，或將其移除。 |
| `/role info` | 顯示身分組的詳細資料。 |
| `/nickname` | 變更成員的暱稱。 |
| `/channel messages` | 釘選、取消釘選或批次清除訊息。 |
| `/channel cooldown` | 設定或重置慢速模式，最長 6 小時。 |
| `/channel invite` | 依照你設定的限制建立邀請。 |
| `/channel nsfw` | 開啟或關閉年齡限制。 |
| `/channel info` 和 `/server` | 顯示頻道或伺服器的詳細資料。 |
| `/news` | [追蹤新聞頻道](../community/news.md)。 |

若要給予身分組，該身分組必須低於你和 Filo 的最高身分組。

## 社群和娛樂 {#community}

| 用途 | 指令 |
| --- | --- |
| 聊天 | `/poll`、`/say`、`/8ball`、`/joke`、`/love`、`/meme` 和 `/owoify` |
| 個人檔案 | `/profile` 和 `/avatar` |
| 點數 | `/daily`、`/credits` 和 `/pay` |
| 隨機 | `/coinflip`、`/random-number` 和 `/random-color` |
| 動漫 | `/anime`、`/manga`、`/interaction` 和 `/reaction` |
| 動物 | `/birds`、`/mammals` 和 `/reptiles` |
| 遊戲統計資料 | `/csgo`、`/fortnite`、`/lol`、`/osu` 和 `/r6s` |
| 其他遊戲 | `/minecraft` 和 `/fortnite-store` |
| 工具 | `/weather`、`/lyrics`、`/ascii`、`/binary`、`/morse` 和 `/shorten` |

`/daily` 每 24 小時會給你 100 到 200 點。加入一位成員即可將獎勵送給對方。`/poll` 接受 2 到 9 個答案。

## 使用右鍵選單 {#context-menus}

開啟成員或訊息的選單，然後選擇 **應用程式**。你不需要輸入指令，就能處分或檢舉成員、釘選訊息或開啟頭像。

## 管理指令使用權 {#access}

開啟 `/setup`，選擇 **Community modules → Commands**（社群模組 → 指令）。選擇停用指令或類別的動作，再從清單中選擇。選擇器不包含 Core、Settings、Private 和 Developer 類別的指令。若要恢復使用，請重新開啟模組並選擇對應的啟用動作。

有人使用已停用的指令時，Filo 會說明無法執行的原因：

```discord-message
channel: general
messages:
  - by: User
    command: /meme
    embed:
      color: error
      text: 🔴 The **meme** command has been disabled by the Guild Administrators.
```

> [!TIP]
> 若要只在部分頻道或只對部分身分組開放指令，請使用 Discord 自己的設定：**伺服器設定 → 整合 → Filo**。

[Filo Wiki 的指令設定（英文）](https://wiki.filobot.xyz/en/modules/commands/disable)
