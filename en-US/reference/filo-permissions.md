---
icon: UserCog
---

# Filo permissions

Let a role use certain Filo commands without giving it Discord permissions that reach beyond the bot.

## Why use them? {#why}

A helper with Discord's **Manage Roles** permission can edit roles by hand. A helper with Filo's **WARN_MEMBERS** permission can only warn members through Filo, and every warning stays in the history.

A member can run a command with either the Discord permission or the Filo one. Filo's permissions add access and never take it away.

## Start from a preset {#presets}

Each preset has a number that sums up its permissions. Open it in the calculator to see or change what it includes.

| Role | Number | What it allows |
| --- | --- | --- |
| [Helper](https://filo.gg/calculator#138753) | `138753` | Warn, mute, and unmute members, delete messages, and view cases |
| [Trial moderator](https://filo.gg/calculator#163681) | `163681` | The above, plus remove warnings, kick, softban, and ban for a time |
| [Moderator](https://filo.gg/calculator#7503859) | `7503859` | The above, plus permanent bans, removing bans, pinned messages, the history, and editing their own cases |
| [Senior moderator](https://filo.gg/calculator#16678903) | `16678903` | The above, plus nicknames, channels, any case, and protection from sanctions |
| [Administrator](https://filo.gg/calculator#8) | `8` | Every Filo command, including setup |

> [!WARN]
> The **Administrator** preset lets a role change every Filo setting. Give it only to people you would trust with the whole server.

## Assign permissions to a role {#assign}

You need Discord's **Administrator** or Filo's **ADMINISTRATOR** permission.

1. Open the [permissions calculator](https://filo.gg/calculator) and select what the role should do.
2. Copy the number.
3. Run the command with the role and the number.

```discord
/core roles permissions role: @Helper permission: 138753
```

```discord-message
channel: staff
messages:
  - by: User
    command: /core roles permissions
    embed:
      color: main
      text: ✅ You have set the **[permissions](#)** for the **<@&Helper>** (345678901234567890) role.
```

A new number replaces the previous one, so include every permission the role should keep. You can configure up to 100 roles. The [muted role](../moderation/muted-role.md) cannot have permissions.

| Command | What it does |
| --- | --- |
| `/core roles view` | Lists the roles and their permissions. |
| `/core roles remove` | Removes every Filo permission from one role. |
| `/core roles reset` | Deletes the settings of all roles, including the muted role. |

## Moderation {#moderation}

| Permission | Number | What it allows |
| --- | --- | --- |
| `WARN_MEMBERS` | `4096` | `/warn` |
| `UNWARN_MEMBERS` | `8192` | `/unwarn` |
| `MUTE_MEMBERS` | `512` | `/mute` |
| `TEMPMUTE_MEMBERS` | `1024` | `/tempmute` |
| `UNMUTE_MEMBERS` | `2048` | `/unmute` |
| `TIMEOUT_MEMBERS` | `1073741824` | `/timeout` |
| `KICK_MEMBERS` | `256` | `/kick` |
| `SOFTBAN_MEMBERS` | `64` | `/softban` |
| `TEMPBAN_MEMBERS` | `32` | `/tempban` |
| `BAN_MEMBERS` | `16` | `/ban` |
| `UNBAN_MEMBERS` | `128` | `/unban` |
| `EVADE_SANCTIONS` | `8388608` | Protects from filters, auto moderation, and sanction commands |

## Cases and history {#cases}

| Permission | Number | What it allows |
| --- | --- | --- |
| `VIEW_HISTORY` | `4194304` | `/history` |
| `VIEW_CASES` | `1` | `/case info` |
| `EDIT_CASES` | `2` | `/case set` on their own cases |
| `MANAGE_CASES` | `4` | View and correct any case |

## Reports {#reports}

| Permission | Number | What it allows |
| --- | --- | --- |
| `REPORT_MEMBERS` | `16777216` | Report members |
| `REPORT_MESSAGES` | `33554432` | Report messages |
| `BYPASS_REPORTS_COOLDOWN` | `67108864` | Send reports without waiting |
| `APPROVE_REPORTS` | `134217728` | Approve reports |
| `DENY_REPORTS` | `268435456` | Deny reports |
| `MANAGE_REPORTS` | `536870912` | Review reports in any way |

## Server management {#management}

| Permission | Number | What it allows |
| --- | --- | --- |
| `ADD_ROLES` | `32768` | `/role add` |
| `REMOVE_ROLES` | `65536` | `/role remove` |
| `MANAGE_NICKNAMES` | `262144` | `/nickname` |
| `MANAGE_CHANNELS` | `524288` | `/channel nsfw` |
| `PURGE_MESSAGES` | `131072` | `/channel messages purge` and `/channel cooldown` |
| `PIN_MESSAGES` | `1048576` | `/channel messages pin` |
| `UNPIN_MESSAGES` | `2097152` | `/channel messages unpin` |
| `ADMINISTRATOR` | `8` | Everything above, setup, and module settings |

> To combine permissions by hand, add their numbers. For example, `4096` and `8192` make `12288`, which lets a role warn members and remove warnings.

[Roles in the Filo Wiki](https://wiki.filobot.xyz/en/modules/guild/role)
