# 不當用語

阻擋含有你不希望出現在伺服器中的詞語的訊息。

## 啟用過濾器 {#enable}

```discord
/anti-bad-words enable
```

過濾器內建一份簡短的英文辱罵詞清單。執行 `/anti-bad-words view` 即可閱讀。清單可能包含冒犯性用語，因此請在團隊頻道中執行指令。

## 編輯清單 {#words}

加入或移除 3 到 30 個字元的詞語，總共最多 100 個。英文大小寫視為相同。

```discord-message
channel: staff
messages:
  - by: User
    command: /anti-bad-words word
    embed:
      color: main
      text: ✅ You have added the word **spoiler** as a bad word.
```

若要移除詞語，請執行相同的指令並使用 `action: Remove`。

## 一般或嚴格過濾 {#aggressive}

Filo 以空格區分詞語。中文句子通常沒有空格，因此中文詞語需要使用嚴格過濾。

| 過濾方式 | 比對內容 | 以 `cat` 為例 |
| --- | --- | --- |
| 一般 | 完整的詞語 | 阻擋 `cat`，允許 `category` |
| 嚴格（aggressive） | 任何位置的詞語，即使包含在其他詞語中 | 阻擋 `cat` 和 `category` |

```discord
/anti-bad-words aggressive-filter action: Enable
```

> [!WARN]
> 嚴格過濾可能會阻擋包含清單詞語的無害文字。啟用時請避免使用太短的詞語。

## 例外 {#exceptions}

使用 `/anti-bad-words channel` 和 `/anti-bad-words role` 排除頻道或身分組。[例外和動作的運作方式](../message-filters.md#exceptions)

[Filo Wiki 的 Anti Bad Words（英文）](https://wiki.filobot.xyz/en/modules/anti-bad-words)
