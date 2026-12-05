# Common Errors

本指南介紹 Filo 的舊版本。

在這裡，您將找到曾經是很多人的錯誤，及一些可能的解決方案.

## 嘗試執行操作時發生錯誤 {#something-went-wrong-when-trying-to-execute-that-action}

### 無 Tracking ID {#without-tracking-id}

只要您沒有開啟權限，就會出現此錯誤，例如：缺乏權限 Filo 的可能會導致發送此錯誤.

**解決方案**: 檢查 Filo 權限是否正確，以及身分組的階級是否有符合模組需求.

### 擁有 Tracking ID {#with-tracking-id}

我們的機器人伺服器 或 Discord API 有著暫時性的錯誤，是導致發生這個問題的原因.

**解決方案**: 通知 Filo 開發團隊，並等待問題解決.

> 可能沒有明確的解決方案，取決於錯誤的原因.

## 那個 `範例` 模組是停用的 {#the-example-module-is-disabled}

當您停用這個必要的模組時才會導致此問題的發生.

**解決方案**: 啟用錯誤消息中指定的必要模組.

## 那個 `範例` 模組雖然是啟用的但仍然無法運作 {#the-example-module-doesn-t-work-even-though-it-s-enabled}

當出現此錯誤時， 其原因可能是：缺乏必要的權限、身分組層級問題的，或是必要的內容已不復存在。由模組發送的信息錯誤，網絡連接問題等.

**解決方案**: 檢查配置是否正確，權限是否正確，身分組層級是否正確.

> 如果您還是不確定模組出錯的原因，請**[聯絡我們](https://filobot.xyz/discord)**.

## 你沒有執行 `範例` 的權限 {#you-don-t-have-permissions-to-run-the-example-command}

當您嘗試執行您無法訪問的指令時會出現此錯誤，例如，沒有伺服器的的指令使用權限.

**解決方案**: 要求您的伺服器管理員為您授權相關指令的必要權限.

> 如果您無法確定您需要哪個權限，請**[聯絡我們](https://filobot.xyz/discord)**.

## 你沒有對這個 `DiscordUser#0000` 執行 `範例` 的權限 {#you-don-t-have-permissions-to-run-the-command-example-to-discorduser-0000}

當您嘗試對身分組層級比您高的使用者執行指令時，會出現此錯誤.

**解決方案**: 請伺服器管理員檢查您的身分組層級，以及指令對象的身分組層級.

## 嘗試聯繫 API 時出錯 {#an-error-occurred-while-trying-to-contact-the-api}

當使用的指令或模組使用第三方 API ，然而它並且未回應時，會出現此錯誤.

**解決方案**: 嘗試稍後採取操作，如果錯誤持續出現，請**[聯絡我們](https://filobot.xyz/discord)**.

## Filo 沒有回應您的指令 {#filo-doesn-t-respond-to-any-command}

當 Discord API 沒有在指令執行時，發送相關訊息給 Filo ，又或者是 Filo 沒有權限讀取內容.

**解決方案**: 請稍後再試，如果錯誤持續出現，請**[聯絡我們](https://filobot.xyz/discord)**.

> 目前沒有針對此錯誤的明確解決方案.
