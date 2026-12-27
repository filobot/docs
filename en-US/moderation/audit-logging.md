---
icon: ScrollText
---

# Audit logs

Send selected server events to a text channel where your moderation team can follow changes.

## Enable logging {#enable}

Create a text channel for the log and give Filo **Manage Webhooks** there. Filo uses a webhook to deliver entries. Reserve a separate channel for member and message reports.

```discord
/logging enable
```

## Select events and destinations {#events}

1. Run `/logging events`, choose **Enable**, and select an event category. You can record an individual event such as a channel update.
2. Run `/logging channel`, choose the destination text channel, then select which events should go there.
3. Use `/logging view` to check the status and destination for each event you enabled.

Each menu waits for your answer for 60 seconds.

```discord-message
channel: staff
messages:
  - by: User
    command: /logging events
    embed:
      color: main
      text: ✅ You have enabled all **message** events.
  - by: User
    command: /logging channel
    embed:
      color: main
      text: ✅ You have set the **[#message-log](#)** channel for all **message** events.
```

## Choose what to record {#categories}

| Category | Events |
| --- | --- |
| Channel | Channels, threads, and stages created, changed, or deleted, and invitations created or deleted |
| Emoji | Emojis created, changed, or deleted |
| Member | Members who join, change, or leave |
| Message | Messages edited, deleted, or purged |
| Role | Roles created, changed, or deleted |
| Sanction | Bans, removed bans, and cases created, changed, or deleted |

> [!TIP]
> Message events fill a channel quickly in a busy server. Send them to their own channel so your team can still find sanctions and role changes.

## Check delivery {#delivery}

If you enabled channel updates, rename a test channel and look for the entry in the log. If it is missing, verify that the event is enabled, its destination is set, and Filo's webhook still exists in that channel.

- If someone deletes the webhook, Filo turns off the events that used it. Choose the channel again with `/logging channel`.
- A channel can hold up to 10 webhooks. If it is full, delete one you no longer use or choose another channel.

> [!IMPORTANT]
> Logs can contain deleted messages. Give access only to the people who need them.

[Logging in the Filo Wiki](https://wiki.filobot.xyz/en/modules/logging)
