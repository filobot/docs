---
icon: Gavel
---

# Sanctions and cases

Warn, mute, kick, or ban a member, and look up what happened before.

## Choose a sanction {#choose}

| Command | What it does | It ends |
| --- | --- | --- |
| `/warn` | Records a warning. | When someone removes it |
| `/timeout` | Uses Discord's timeout, so the member can read but not take part. | After up to 28 days |
| `/tempmute` | Gives the muted role for a time. | After up to 31 days |
| `/mute` | Gives the muted role. | When someone removes it |
| `/kick` | Removes the member, who can join again. | Right away |
| `/softban` | Removes the member and deletes their recent messages. They can join again. | Right away |
| `/tempban` | Bans the user for a time. | After up to 31 days |
| `/ban` | Bans the user, even if they are not in the server. | When someone removes it |

`/mute` and `/tempmute` need a [muted role](muted-role.md). A timeout does not.

## Sanction a member {#sanction}

Write the reason and, for a temporary sanction, the time. Write the time as a number and a letter, such as `30m`, `12h`, or `7d`.

```discord
/tempmute user: @Zed time: 1h reason: Spamming in #general
```

Filo confirms the sanction and gives it a case number.

```discord-message
channel: staff
messages:
  - by: User
    command: /warn
    embed:
      color: warn
      text: ✅ You have warned **[Zed](#)** (123456789012345678) successfully.
      fields:
        - name: Case ID
          value: "#15"
        - name: Reason
          value: Advertising in general
```

The member also receives a direct message. Add `silent: Yes` to skip it. [Direct message notifications](dm-notifications.md)

You can also open the menu on a member or a message and choose **Apps**. Filo's actions there cover the same sanctions.

## Delete recent messages {#message-history}

`/ban`, `/tempban`, and `/softban` accept `message-history` to choose how much of the user's history Discord deletes. If you leave it out, they delete the last 7 days.

## Remove a sanction {#remove}

| To remove | Use |
| --- | --- |
| A warning | `/unwarn`, with `case` to choose which one |
| A mute | `/unmute` |
| A timeout | `/untimeout` |
| A ban | `/unban` |

Filo removes temporary sanctions when their time ends. If someone applied the mute, timeout, or ban without Filo, there is no case to close. Add `force: Yes` to remove it anyway.

## Look up a member's history {#history}

Run `/history` to see every sanction of a user. Use a case number to read or correct one of them:

```discord
/case info case: 15
/case set case: 15 reason: Advertising another server in #general
```

With **Manage Roles** or Filo's **MANAGE_CASES** permission you can correct any case. With **EDIT_CASES** you can correct the cases you created. A reason can have up to 512 characters.

## Who can sanction whom? {#who}

Each command needs a Discord permission or its equivalent among [Filo's permissions](../reference/filo-permissions.md).

| Commands | Discord permission |
| --- | --- |
| `/warn`, `/mute`, `/tempmute`, `/case`, and `/history` | **Manage Roles** |
| `/timeout` | **Moderate Members** |
| `/kick` | **Kick Members** |
| `/ban`, `/tempban`, and `/softban` | **Ban Members** |

You cannot sanction yourself, a bot, the server owner, or a member with **Administrator**, **Manage Server**, or **EVADE_SANCTIONS**. The member's highest role must sit below yours and below Filo's.

> [!TIP]
> Let Filo escalate for you. With [auto moderation](auto-moderation.md), several warnings can turn into a mute or a ban.
