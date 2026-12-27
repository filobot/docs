# 外部連結

只允許你信任的連結，並阻擋其他連結。

## 啟用過濾器 {#enable}

```discord
/anti-external-links enable
```

啟用後，過濾器會阻擋 Discord 和 Filo 以外的所有連結。公布這項規則之前，請先加入社群常用的網站。

## 允許網站 {#allow}

最多可以加入 100 個連結。每個連結都必須以 `https://` 開頭，長度介於 3 到 200 個字元。使用 `*` 可以一次涵蓋多個網址。

| 要允許的內容 | 加入 |
| --- | --- |
| 單一頁面 | `https://example.com/rules` |
| 某個子網域的所有頁面 | `https://wiki.example.com/*` |
| 某個網站及其子網域的所有頁面 | `https://*.example.com/*` |

如果結尾沒有 `/*`，Filo 只會允許該頁面。

```discord-message
channel: staff
messages:
  - by: User
    command: /anti-external-links link
    embed:
      color: main
      text: ✅ You have added the **https://example.com/rules** link to the list of ignored links.
```

若要移除網站，請執行相同的指令並使用 `action: Remove`。

## Discord 和 Filo 的連結 {#discord-and-filo}

這些連結有自己的開關，因此無法將它們的網域加入清單。

```discord
/anti-external-links discord action: Disable
/anti-external-links filo action: Disable
```

關閉開關後，過濾器也會阻擋這些連結。如果只想阻擋其他伺服器的邀請，請改用[邀請過濾器](invites.md)。

## 例外 {#exceptions}

你也可以使用 `/anti-external-links channel` 和 `/anti-external-links role` 排除整個頻道或身分組。例如，排除成員分享作品的頻道。[例外和動作的運作方式](../message-filters.md#exceptions)

[Filo Wiki 的 Anti External Links（英文）](https://wiki.filobot.xyz/en/modules/anti-external-links)
