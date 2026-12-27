# 訊息變數

查詢 Filo 在歡迎訊息和離開訊息中，會替換成成員和伺服器資料的變數。

## 變數如何運作 {#how-they-work}

在訊息的任何位置寫入變數和它的雙大括號。成員加入或離開時，Filo 會替換變數。

```text
{{@user}}，你是 {{server.name}} 的第 {{server.members}} 位成員！
```

```discord-message
channel: 歡迎
messages:
  - text: "<@Zed>，你是 Night Owls 的第 1,284 位成員！"
```

如果伺服器沒有該項資料，例如橫幅或自訂網址，Filo 會留空。拼錯的變數會照你輸入的樣子留在訊息中。

## 成員 {#member}

| 變數 | 顯示內容 | 範例 |
| --- | --- | --- |
| `{{@user}}` | 提及 | `@Zed` |
| `{{user.name}}` | 使用者名稱 | `zed` |
| `{{user.tag}}` | 使用者名稱，以及它的辨識碼（如果有） | `zed` |
| `{{user.discriminator}}` | 辨識碼 | `0` |
| `{{user.id}}` | 使用者 ID | `123456789012345678` |
| `{{user.registrationDate}}` | 帳號建立日期 | `2021/05/13 @ 00:00 (5 年前)` |
| `{{user.url}}` | 個人檔案連結 | `https://discord.com/users/…` |
| `{{user.avatar}}` | 頭像 ID | `a_1b2c3d` |
| `{{user.avatarURL}}` | 頭像連結 | `https://cdn.discordapp.com/avatars/…` |

> 大多數 Discord 帳號已經沒有辨識碼。對這些帳號來說，`{{user.name}}` 和 `{{user.tag}}` 可能會顯示相同內容。

## 伺服器 {#server}

| 變數 | 顯示內容 | 範例 |
| --- | --- | --- |
| `{{server.name}}` 或 `{{server}}` | 伺服器名稱 | `Night Owls` |
| `{{server.id}}` | 伺服器 ID | `123456789012345678` |
| `{{server.description}}` | 伺服器說明 | `深夜玩家的聚會所` |
| `{{server.members}}` | 含分隔符號的成員人數 | `1,284` |
| `{{server.memberCount}}` | 不含分隔符號的成員人數 | `1284` |
| `{{@server.owner}}` | 提及擁有者 | `@User` |
| `{{server.ownerID}}` | 擁有者的使用者 ID | `123456789012345678` |
| `{{server.creationDate}}` | 伺服器建立日期 | `2021/05/13 @ 00:00 (5 年前)` |
| `{{server.language}}` | Discord 中的偏好語言 | `zh-TW` |
| `{{server.vanityURL}}` | 自訂邀請連結 | `https://discord.gg/…` |
| `{{server.vanityCode}}` | 自訂邀請連結的代碼 | `night-owls` |

> 在擁有 1,000 位以上成員的伺服器中，兩個擁有者變數會顯示受保護的提示，而不是擁有者。

日期使用 Discord 自己的格式，因此每位讀者都會看到自己時區和語言的日期。

## 加成和安全 {#boosts-and-safety}

| 變數 | 顯示內容 | 範例 |
| --- | --- | --- |
| `{{server.premiumTier}}` | 加成等級 | `Tier 1` |
| `{{server.premiumSubscriptions}}` | 含分隔符號的加成次數 | `1,024` |
| `{{server.premiumSubscriptionCount}}` | 不含分隔符號的加成次數 | `1024` |
| `{{server.verificationLevel}}` | 驗證等級 | `Medium` |
| `{{server.explicitContentFilter}}` | 敏感內容過濾器 | `All members` |
| `{{server.nsfwLevel}}` | 年齡限制等級 | `None` |

## 頻道 {#channels}

每個頻道都有一個用來提及的變數，以及一個顯示 ID 的變數。

| 頻道 | 提及 | ID |
| --- | --- | --- |
| 規則 | `{{server.rulesChannel}}` | `{{server.rulesChannelID}}` |
| 系統訊息 | `{{server.systemChannel}}` | `{{server.systemChannelID}}` |
| 社群更新 | `{{server.publicUpdatesChannel}}` | `{{server.publicUpdatesChannelID}}` |
| 閒置語音頻道 | `{{server.afkChannel}}` | `{{server.afkChannelID}}` |

`{{server.afkTimeout}}` 會顯示 Discord 在幾秒後移動閒置的成員。

## 圖片 {#images}

| 圖片 | 連結 | ID |
| --- | --- | --- |
| 圖示 | `{{server.iconURL}}` | `{{server.icon}}` |
| 橫幅 | `{{server.bannerURL}}` | `{{server.banner}}` |
| 邀請背景 | `{{server.inviteSplashURL}}` | `{{server.inviteSplash}}` |
| 探索圖片 | `{{server.discoverySplashURL}}` | `{{server.discoverySplash}}` |

[Filo Wiki 的變數（英文）](https://wiki.filobot.xyz/en/modules/welcomes/variables)
