# 自動管理

設定管理等級，在成員符合你選擇的條件時執行處分。

## 從預設等級開始 {#default-levels}

Filo 內建四個依據有效警告數量的等級。啟用模組前，請先檢查這些等級。

| 有效警告 | 處分 |
| --- | --- |
| 3 | 踢出 |
| 6 | 限時禁言 1 小時 |
| 9 | 禁言 |
| 12 | 限時停權 14 天 |

你的團隊和[訊息過濾器](message-filters.md)發出的警告都會計入。

> [!IMPORTANT]
> 等級生效後，它計算過的警告就不再計入。使用預設等級時，成員會在第三次警告時遭到踢出，並重新從零開始計算，因此後面的等級很少生效。[建立逐步加重的等級](#escalate)

```discord-message
channel: general
messages:
  - embed:
      color: warn
      text: ✅ **[Zed](#)** (123456789012345678) has been warned from the guild.
      fields:
        - name: Case ID
          value: "#18"
        - name: Reason
          value: The message you have sent is very similar to the previous ones.
  - embed:
      color: kick
      text: ✅ **[Zed](#)** (123456789012345678) has been kicked from the guild.
      fields:
        - name: Case ID
          value: "#19"
        - name: Reason
          value: "Meet the requirements of the Auto Moderation level #1."
```

## 開啟模組 {#open}

執行 `/setup`。選擇 **Moderation modules**（管理模組），再選擇 **Auto Moderation**（自動管理）。開啟設定，檢查現有的等級。

## 設定等級 {#level}

建立等級並加入條件。如果規則以多次警告為依據，請選擇依類型計算的成員處分總數，選擇警告，並輸入比較方式和門檻。選單也提供以成員身分組為依據的條件。選擇該等級的處分，並視需要設定時間長度。

最多可以有 5 個等級，每個等級最多 3 個條件。如果沒有某個條件就絕不能執行該等級，請將條件標示為必要。

| 條件 | 使用範例 |
| --- | --- |
| 處分次數 | 過去一週內三次警告 |
| 身分組 | 沒有 **已驗證** 身分組的成員 |
| 顯示名稱、使用者名稱或暱稱 | 冒充你團隊的帳號 |
| 成員資格審查 | 尚未接受規則的成員 |
| 個人檔案徽章 | Discord 標示為垃圾訊息發送者的帳號 |

可用的處分有 Warn（警告）、Kick（踢出）、Mute（禁言）、Temporary mute（限時禁言）、Timeout、Ban（停權）、Temporary ban（限時停權）和 Softban。限時處分為 1 分鐘到 31 天，Timeout 最長 28 天。[設定禁言身分組](muted-role.md)後，才會出現兩種禁言。

> [!TIP]
> 名稱條件只應與其他條件一起使用。Filo 也會比對相似的名稱，因此只依據名稱的等級可能會波及無辜的成員。

## 建立逐步加重的等級 {#escalate}

讓每個等級計算前一個等級的處分。即使造成先前處分的警告不再計入，該處分本身仍會計入。

| 等級 | 條件 | 處分 |
| --- | --- | --- |
| 1 | 3 次警告 | 限時禁言 1 小時 |
| 2 | 2 次限時禁言 | 踢出 |
| 3 | 2 次踢出 | 限時停權 14 天 |

## Filo 何時檢查等級？ {#checks}

成員加入、傳送或編輯訊息，或收到警告時，Filo 會進行檢查。每個人最多每 60 秒檢查一次，因此處分可能會在下一則訊息時才執行，而不是立即執行。

> [!TIP]
> 請使用「Greater than or equal to」（大於或等於），而不是「Equal to」（等於）。如果成員在一分鐘內收到多次警告，次數可能會直接跳過指定的數字。

## 檢查規則 {#review}

開啟模組設定，一併檢查條件和處分。確認哪些身分組應該例外，準備好後再啟用模組。最多可以排除 25 個身分組。

[Filo Wiki 的自動管理（英文）](https://wiki.filobot.xyz/en/modules/auto-moderation)
