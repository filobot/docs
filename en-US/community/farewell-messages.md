---
icon: DoorOpen
---

# Farewell messages

Post a message when a member leaves your server.

## Set up the farewell channel {#channel}

1. Run `/farewells enable`.
2. Use `/farewells channel` to choose a text channel. Filo needs **View Channel** and **Send Messages** there.
3. Use `/farewells type` to select a plain message or an embed. For embeds, give Filo **Embed Links** too.

This is the default message:

```discord-message
channel: goodbye
messages:
  - text: |
      Goodbye **Zed**! 😧
      We look forward to your return in **Night Owls**. 👋
```

## Write the message {#message}

Run `/farewells message`, then send your text in the same channel within two minutes. It can have between 10 and 2,048 characters.

```text
{{user.name}} has left {{server.name}}. We are now {{server.members}} members.
```

> [!TIP]
> Write `{{user.name}}` or `{{user.tag}}` in a farewell. A mention of someone who has left can appear as a number instead of a name.

[See every message variable](message-variables.md)

## Check or undo the setup {#review}

Run `/farewells view` to check the settings, `/farewells disable` to pause the messages, and `/farewells reset` to delete the settings.

> Farewells also appear when a member is kicked or banned. To know why someone left, [record sanctions in your logs](../moderation/audit-logging.md#events).

[Farewells in the Filo Wiki](https://wiki.filobot.xyz/en/modules/farewells)
