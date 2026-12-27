---
icon: Funnel
---

# Message filters

Choose which messages Filo should stop, what happens to the person who sends them, and who is exempt.

## Choose your filters {#filters}

Each filter is a separate module with its own command.

| Filter | What it stops |
| --- | --- |
| [Scam links](filters/scam-links.md) | Links to known phishing and scam sites |
| [External links](filters/external-links.md) | Links to any site outside your list |
| [Invites](filters/invites.md) | Invitations to other Discord servers |
| [Bad words](filters/bad-words.md) | Words from a list you control |
| [Mass mentions](filters/mass-mentions.md) | Messages that mention too many people |
| [Repeated text](filters/repeated-text.md) | Messages that repeat the same words |
| [Spam](filters/spam.md) | Many messages in a few seconds |

Filo checks a message in the order of this table and stops at the first match, so one message never receives two sanctions. It also checks messages again when someone edits them.

> [!TIP]
> Start with **Scam links** and **Spam**. They need little setup and rarely affect a normal conversation.

## Turn on a filter {#enable}

Enable the module before you change its settings. Every filter follows the same steps, so replace `anti-spam` with the command from each guide.

```discord-message
channel: staff
messages:
  - by: User
    command: /anti-spam enable
    embed:
      color: main
      text: |
        ✅ The **anti spam** module has been successfully enabled.

        **TIP**: Set the action by executing this command: **/anti-spam action**.
  - by: User
    command: /anti-spam action
    embed:
      color: main
      text: ✅ You have set the **temporary mute** action for the **anti spam** module.
```

## Choose the action {#action}

The default action is **Delete message & warn**. Use the `action` subcommand to choose another one.

| Action | What happens |
| --- | --- |
| Delete message | The message disappears and the member receives no sanction. |
| Warn | The member receives a warning and the message stays. |
| Delete message & warn | The message disappears and the member receives a warning. |
| Mute | The member receives the muted role until someone removes it. |
| Temporary mute | The member receives the muted role for the time you set. |
| Kick | The member leaves the server and can join again. |
| Softban | The member leaves the server and Discord deletes their recent messages. They can join again. |
| Temporary ban | The member cannot join again until the time ends. |
| Ban | The member cannot join again until someone removes the ban. |

A temporary action needs a `time` between 1 minute and 31 days.

```discord
/anti-spam action action: Temporary mute time: 1h
```

Every action from **Mute** down also deletes the message. The three bans delete the member's messages from the last 7 days. For either mute, [set up the muted role](muted-role.md) first.

> Warnings from filters count toward your [auto moderation levels](auto-moderation.md). You can let filters warn and leave the harder decisions to the levels.

## Exempt channels and roles {#exceptions}

Add up to 100 channels and 100 roles that the filter should ignore.

```discord
/anti-invites channel action: Add channel: #partners
/anti-invites role action: Add role: @Partners
```

Filters never act on these members:

- The server owner and anyone with **Administrator** or **Manage Server**.
- Members with the **EVADE_SANCTIONS** [Filo permission](../reference/filo-permissions.md).
- Members whose highest role is level with Filo's or above it.
- Bots and webhooks.

## Check that it works {#check}

In the channels you want to protect, Filo needs **View Channel**, **Send Messages**, **Embed Links**, **Use External Emojis**, and **Manage Messages**. In threads it also needs **Manage Threads** and **Send Messages in Threads**. If one is missing, the filter does nothing there and shows no error.

Test with an account that has no staff role, because the exceptions above also cover you.

| Command | What it does |
| --- | --- |
| `/anti-spam view` | Shows the status, action, and exceptions. |
| `/anti-spam disable` | Pauses the filter and keeps its settings. |
| `/anti-spam reset` | Deletes its settings after you confirm. |

[Actions in the Filo Wiki](https://wiki.filobot.xyz/en/modules/actions-list)
