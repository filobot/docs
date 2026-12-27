---
icon: MicOff
---

# Muted role

Create the role that `/mute`, `/tempmute`, and the message filters give to members who should not write for a while.

## Let Filo create the role {#create}

Give Filo **Manage Roles** and **Manage Channels**, then run this command without options:

```discord
/core roles muted
```

Filo creates a role named **Muted** and denies writing in each channel, at about one channel per second. In a server with many channels, wait a few minutes before you use it.

```discord-message
channel: staff
messages:
  - by: User
    command: /core roles muted
    embed:
      color: main
      text: ✅ You have successfully set the **Muted** role.
```

## Use your own role {#existing}

If you already have a role for this, choose it. Filo keeps its channel permissions as they are.

```discord
/core roles muted role: @Silenced
```

Place the role below Filo's highest role so that Filo can assign it.

## Check it {#check}

1. Give the role to a test account with no other roles.
2. Try to write in a public channel, a thread, and a voice channel.
3. If the account can write, check that no other role allows it in that channel.

Filo also applies the muted role to the text, announcement, voice, and stage channels you create later. It needs **View Channel**, **Manage Roles**, and **Manage Channels** in them.

> [!WARN]
> Filo does not add the role to a forum you create later. Deny **Send Messages in Posts** and **Create Posts** to the muted role yourself.

## Muted role or timeout? {#timeout}

A [timeout](sanctions.md#choose) needs no role and lasts up to 28 days. Use the muted role for a mute without an end date, or to let muted members write in one channel, such as an appeals channel.

> A member who leaves and comes back loses the role. [Turn on mute evasion](mute-evasion.md) to act when that happens.

[Muted role in the Filo Wiki](https://wiki.filobot.xyz/en/modules/guild/muted)
