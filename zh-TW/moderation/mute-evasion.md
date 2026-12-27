# 規避禁言

將禁言期間為了逃避處分而離開伺服器的成員停權。

## 啟用模組 {#enable}

```discord
/anti-evasion enable
```

如果有人離開，而且最近一次處分是仍然有效的禁言或限時禁言，模組就會採取行動。它不會檢查 Timeout，因為成員回來時 Discord 會保留 Timeout。

## 選擇停權方式 {#action}

Filo 預設執行 24 小時的限時停權。你可以選擇 1 分鐘到 31 天之間的其他時間，或沒有結束日期的停權。

```discord
/anti-evasion action action: Temporary ban time: 3d
```

```discord-message
channel: staff
messages:
  - by: User
    command: /anti-evasion action
    embed:
      color: main
      text: ✅ You have set the **temporary ban** action for the **anti evasion** module.
```

兩種停權都會刪除成員最近 7 天的訊息。Filo 需要 **對成員停權** 權限。

## 檢查設定 {#review}

執行 `/anti-evasion view` 檢查動作，執行 `/anti-evasion disable` 暫停模組，執行 `/anti-evasion reset` 刪除設定。

> 停權會出現在成員的紀錄中，原因為「The user has left the guild to evade an active sanction.」（使用者為了規避有效的處分而離開伺服器）。

[Filo Wiki 的 Anti Evasion（英文）](https://wiki.filobot.xyz/en/modules/anti-evasion)
