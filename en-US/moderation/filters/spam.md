---
icon: MessagesSquare
---

# Spam

Stop members who send many messages in a few seconds.

## Turn it on {#enable}

```discord
/anti-spam enable
```

The filter acts in two situations:

- Someone sends the **same message** too many times within 5 seconds. The default limit is 4.
- Someone sends **5 messages of any kind** within 5 seconds.

## Set the limit for equal messages {#duplicates}

Lower the limit to 2 or 3 if your members rarely repeat a message.

```discord
/anti-spam duplicates threshold: 3 time: 5s
```

```discord-message
channel: staff
messages:
  - by: User
    command: /anti-spam duplicates
    embed:
      color: main
      text: ✅ You have set that only **3** messages can be sent every **5 seconds**.
```

> The command accepts up to 60 messages and a time of up to 1 minute. Filo compares messages from the last 5 seconds and any 5 messages already trigger the filter, so higher values have no practical effect.

> [!TIP]
> A **Temporary mute** of a few minutes gives a member time to calm down without removing them from the server. [Choose the action](../message-filters.md#action)

## Exceptions {#exceptions}

Use `/anti-spam channel` and `/anti-spam role` to exempt a channel or a role. Consider your bot commands and counting channels, where people send short messages quickly. [How exceptions work](../message-filters.md#exceptions)

[Anti Spam in the Filo Wiki](https://wiki.filobot.xyz/en/modules/anti-spam)
