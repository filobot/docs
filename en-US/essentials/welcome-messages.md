---
icon: FileText
---

# Welcome messages

Greet each new member in a channel of your choice. You can also give newcomers a role when they join.

## Set up the welcome channel {#channel}

1. Run `/welcomes enable` and select **Welcome message**.
2. Use `/welcomes channel` to choose a text channel where Filo can view and send messages.
3. Use `/welcomes type` to select a plain message or an embed. For embeds, give Filo **Embed Links** in the destination channel.

## Write the message {#message}

Run `/welcomes message` and send your text in the channel where you ran the command. You have two minutes to reply. Use `{{@user}}` to mention the new member and `{{server.name}}` for the server name.

```text
Hi {{@user}}! Welcome to {{server.name}}. Introduce yourself when you're ready.
```

Run `/welcomes view` to check the destination, format, and saved message.

## Assign a welcome role {#role}

Run `/welcomes enable` again, select **Welcome role**, then use `/welcomes role` to choose the role. Give Filo **Manage Roles** and place its role above the welcome role. Choose a regular server role that your team manages.

[Welcome messages in the Filo Wiki](https://wiki.filobot.xyz/en/modules/welcomes)
