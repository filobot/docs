# 成員計數器

在語音頻道名稱或 Filo 的暱稱中顯示伺服器的成員人數。

## 在頻道中顯示人數 {#channel}

1. 為計數器建立一個語音頻道。如果不希望成員加入該頻道，請拒絕 `@everyone` 的 **連接** 權限。
2. 在該頻道給予 Filo **檢視頻道**、**連接** 和 **管理頻道** 權限。
3. 執行 `/member-counter enable`，並選擇 **Member counter channel**（成員計數器頻道）。
4. 使用 `/member-counter channel` 選擇語音頻道。

預設名稱是 `👥 Members: {{members}}`。

## 變更名稱 {#name}

執行 `/member-counter name`，並在要顯示數字的位置加入 `{{members}}`。

```discord
/member-counter name name: 🦉 成員：{{members}}
```

> [!WARN]
> 最後的名稱連同數字不可超過 32 個字元。如果超過，模組會自動停用。

## 在 Filo 的暱稱中顯示人數 {#nickname}

執行 `/member-counter enable`，並選擇 **Member counter nickname**（成員計數器暱稱）。接著使用 `/member-counter nickname` 撰寫包含 `{{members}}` 的暱稱。Discord 也將暱稱限制為 32 個字元。Filo 需要 **更改暱稱** 權限。

## 數字何時會更新？ {#updates}

成員加入或離開時，Filo 會更新人數，最多每 15 分鐘一次。在活躍的伺服器中，數字可能會延遲幾分鐘。

如果頻道消失，或 Filo 失去所需的權限，模組會自動停用。請先解決原因，再重新啟用。執行 `/member-counter view` 檢查狀態，或執行 `/member-counter reset` 刪除設定。

[Filo Wiki 的成員計數器（英文）](https://wiki.filobot.xyz/en/modules/member-counter)
