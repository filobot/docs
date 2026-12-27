# Filo 權限

讓身分組使用特定的 Filo 指令，而不必給予影響範圍超出機器人的 Discord 權限。

## 為什麼要使用？ {#why}

具有 Discord **管理身分組** 權限的協助人員可以手動編輯身分組。具有 Filo **WARN_MEMBERS** 權限的協助人員只能透過 Filo 警告成員，而且每次警告都會留在紀錄中。

成員只要具有 Discord 權限或 Filo 權限其中之一，就可以執行指令。Filo 的權限只會增加使用權，絕不會減少。

## 從預設組合開始 {#presets}

每個預設組合都有一個代表其權限的數字。在計算機中開啟它，即可查看或變更包含的內容。

| 身分組 | 數字 | 允許的操作 |
| --- | --- | --- |
| [協助人員](https://filo.gg/calculator#138753) | `138753` | 警告、禁言和解除禁言成員、刪除訊息，以及檢視案件 |
| [實習管理人員](https://filo.gg/calculator#163681) | `163681` | 包含上述內容，還可以移除警告、踢出、Softban 和限時停權 |
| [管理人員](https://filo.gg/calculator#7503859) | `7503859` | 包含上述內容，還可以永久停權、解除停權、釘選訊息、檢視紀錄，以及編輯自己的案件 |
| [資深管理人員](https://filo.gg/calculator#16678903) | `16678903` | 包含上述內容，還可以管理暱稱、頻道和任何案件，並且不受處分 |
| [管理員](https://filo.gg/calculator#8) | `8` | 所有 Filo 指令，包含設定 |

> [!WARN]
> **管理員** 組合可以讓身分組變更所有 Filo 設定。請只給予你願意託付整個伺服器的人。

## 為身分組指派權限 {#assign}

你需要 Discord 的 **管理員** 權限或 Filo 的 **ADMINISTRATOR** 權限。

1. 開啟[權限計算機](https://filo.gg/calculator)，選擇身分組應該能執行的操作。
2. 複製數字。
3. 使用身分組和數字執行指令。

```discord
/core roles permissions role: @協助人員 permission: 138753
```

```discord-message
channel: staff
messages:
  - by: User
    command: /core roles permissions
    embed:
      color: main
      text: ✅ You have set the **[permissions](#)** for the **<@&協助人員>** (345678901234567890) role.
```

新的數字會取代先前的數字，因此請包含身分組應該保留的所有權限。最多可以設定 100 個身分組。[禁言身分組](../moderation/muted-role.md)無法擁有權限。

| 指令 | 功能 |
| --- | --- |
| `/core roles view` | 列出身分組及其權限。 |
| `/core roles remove` | 移除一個身分組的所有 Filo 權限。 |
| `/core roles reset` | 刪除所有身分組的設定，包含禁言身分組。 |

## 管理 {#moderation}

| 權限 | 數字 | 允許的操作 |
| --- | --- | --- |
| `WARN_MEMBERS` | `4096` | `/warn` |
| `UNWARN_MEMBERS` | `8192` | `/unwarn` |
| `MUTE_MEMBERS` | `512` | `/mute` |
| `TEMPMUTE_MEMBERS` | `1024` | `/tempmute` |
| `UNMUTE_MEMBERS` | `2048` | `/unmute` |
| `TIMEOUT_MEMBERS` | `1073741824` | `/timeout` |
| `KICK_MEMBERS` | `256` | `/kick` |
| `SOFTBAN_MEMBERS` | `64` | `/softban` |
| `TEMPBAN_MEMBERS` | `32` | `/tempban` |
| `BAN_MEMBERS` | `16` | `/ban` |
| `UNBAN_MEMBERS` | `128` | `/unban` |
| `EVADE_SANCTIONS` | `8388608` | 不受過濾器、自動管理和處分指令影響 |

## 案件和紀錄 {#cases}

| 權限 | 數字 | 允許的操作 |
| --- | --- | --- |
| `VIEW_HISTORY` | `4194304` | `/history` |
| `VIEW_CASES` | `1` | `/case info` |
| `EDIT_CASES` | `2` | 對自己的案件使用 `/case set` |
| `MANAGE_CASES` | `4` | 檢視和更正任何案件 |

## 檢舉 {#reports}

| 權限 | 數字 | 允許的操作 |
| --- | --- | --- |
| `REPORT_MEMBERS` | `16777216` | 檢舉成員 |
| `REPORT_MESSAGES` | `33554432` | 檢舉訊息 |
| `BYPASS_REPORTS_COOLDOWN` | `67108864` | 送出檢舉時不需等待 |
| `APPROVE_REPORTS` | `134217728` | 核准檢舉 |
| `DENY_REPORTS` | `268435456` | 拒絕檢舉 |
| `MANAGE_REPORTS` | `536870912` | 以任何方式審查檢舉 |

## 伺服器管理 {#management}

| 權限 | 數字 | 允許的操作 |
| --- | --- | --- |
| `ADD_ROLES` | `32768` | `/role add` |
| `REMOVE_ROLES` | `65536` | `/role remove` |
| `MANAGE_NICKNAMES` | `262144` | `/nickname` |
| `MANAGE_CHANNELS` | `524288` | `/channel nsfw` |
| `PURGE_MESSAGES` | `131072` | `/channel messages purge` 和 `/channel cooldown` |
| `PIN_MESSAGES` | `1048576` | `/channel messages pin` |
| `UNPIN_MESSAGES` | `2097152` | `/channel messages unpin` |
| `ADMINISTRATOR` | `8` | 上述所有內容、設定選單和模組設定 |

> 若要手動組合權限，請將數字相加。例如，`4096` 加上 `8192` 等於 `12288`，可以讓身分組警告成員並移除警告。

[Filo Wiki 的身分組（英文）](https://wiki.filobot.xyz/en/modules/guild/role)
