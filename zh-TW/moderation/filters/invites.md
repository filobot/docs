# 邀請

阻擋其他 Discord 伺服器的邀請，並選擇允許哪些伺服器。

## 啟用過濾器 {#enable}

```discord
/anti-invites enable
```

你自己伺服器的邀請一律允許。除非你另行設定，Filo 也會忽略 Discord 官方伺服器和 Filo 伺服器的邀請。過期和無效的邀請會視為其他伺服器的邀請。

```discord-message
channel: general
messages:
  - author: Zed
    text: 加入我的伺服器！ discord.gg/example
  - embed:
      color: warn
      text: ✅ **[Zed](#)** (123456789012345678) has been warned from the guild.
      fields:
        - name: Case ID
          value: "#13"
        - name: Reason
          value: The message you have sent contains a guild invite.
```

## 允許伺服器 {#allow}

使用 ID 最多可以加入 100 個伺服器。若要複製 ID，請在 Discord 的進階設定中開啟 **開發者模式**，然後開啟伺服器名稱的選單，選擇 **複製伺服器 ID**。

```discord
/anti-invites guild action: Add guild: 123456789012345678
```

## 官方伺服器 {#official-servers}

變更處理官方伺服器邀請的方式：

```discord
/anti-invites discord action: Disable
/anti-invites filo action: Disable
```

關閉開關後，過濾器也會阻擋這些邀請。

## 例外 {#exceptions}

使用 `/anti-invites channel` 排除合作夥伴頻道或自我宣傳頻道，使用 `/anti-invites role` 排除身分組。[例外和動作的運作方式](../message-filters.md#exceptions)

[Filo Wiki 的 Anti Invites（英文）](https://wiki.filobot.xyz/en/modules/anti-invites)
