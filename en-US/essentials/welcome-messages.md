---
icon: PartyPopper
---

# Welcome messages

Greet each new member in a channel of your choice. You can also give newcomers a role when they join.

## Set up the welcome channel {#channel}

1. Run `/welcomes enable` and select **Welcome message**.
2. Use `/welcomes channel` to choose a text channel where Filo can view and send messages.
3. Use `/welcomes type` to select a plain message or an embed. For embeds, give Filo **Embed Links** in the destination channel.

From that moment, each new member receives the default message:

```discord-message
channel: welcome
messages:
  - text: |
      Welcome <@Zed> to the server **Night Owls**! 😉
      Thanks to you we are **1,284** total members! 🎉
```

## Write the message {#message}

Run `/welcomes message`. Filo waits for your text in the same channel for two minutes. The message can have between 10 and 2,048 characters.

```discord-message
channel: staff
messages:
  - by: User
    command: /welcomes message
    embed:
      color: warning
      text: ⚠️ Waiting for you to send a message to set it in the **welcomes** module.
  - author: User
    text: "Hi {{@user}}! Welcome to {{server.name}}. Introduce yourself when you're ready."
```

Filo replaces the words between double braces when someone joins. Use `{{@user}}` to mention the new member and `{{server.name}}` for the server name.

```text
Hi {{@user}}! Welcome to {{server.name}}. Introduce yourself when you're ready.
```

[See every message variable](../community/message-variables.md)

## Assign a welcome role {#role}

Run `/welcomes enable` again, select **Welcome role**, then use `/welcomes role` to choose the role. Give Filo **Manage Roles** and place its role above the welcome role. Choose a regular server role that your team manages.

Bots do not receive the welcome role. If your server uses membership screening, members who have not accepted the rules when they join do not receive it either.

## Check or undo the setup {#review}

| Command | What it does |
| --- | --- |
| `/welcomes view` | Shows the status, destination, format, message, and role. |
| `/welcomes disable` | Pauses the message or the role and keeps the settings. |
| `/welcomes reset` | Deletes the module's settings after you confirm. |

If a member joins and nothing happens, check that the module is enabled, that the channel still exists, and that Filo can write there. [Check channel permissions](permissions.md#channel-access)

[Welcome messages in the Filo Wiki](https://wiki.filobot.xyz/en/modules/welcomes)
