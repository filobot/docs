---
icon: Users
---

# Member counter

Show how many members your server has in a voice channel name or in Filo's nickname.

## Show the count in a channel {#channel}

1. Create a voice channel for the counter. Deny **Connect** to `@everyone` if you don't want members to join it.
2. Give Filo **View Channel**, **Connect**, and **Manage Channels** in that channel.
3. Run `/member-counter enable` and select **Member counter channel**.
4. Use `/member-counter channel` to choose the voice channel.

The default name is `👥 Members: {{members}}`.

## Change the name {#name}

Run `/member-counter name` and include `{{members}}` where the number should appear.

```discord
/member-counter name name: 🦉 Owls: {{members}}
```

> [!WARN]
> Keep the finished name within 32 characters, counting the number. If it is longer, the module turns itself off.

## Show the count in Filo's nickname {#nickname}

Run `/member-counter enable` and select **Member counter nickname**. Then use `/member-counter nickname` to write it with `{{members}}`. Discord also limits nicknames to 32 characters. Filo needs **Change Nickname**.

## When does the number change? {#updates}

Filo updates the count when a member joins or leaves, at most once every 15 minutes. The number can lag behind for a few minutes in a busy server.

If the channel disappears or Filo loses a permission it needs, the module turns itself off. Fix the cause, then enable it again. Run `/member-counter view` to check its status or `/member-counter reset` to delete the settings.

[Member counter in the Filo Wiki](https://wiki.filobot.xyz/en/modules/member-counter)
