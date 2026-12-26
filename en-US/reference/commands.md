---
icon: Terminal
---

# Command reference

Find the right command in Discord and control which commands are available in your server.

## Browse the command list {#browse}

Type `/` in a Discord channel, then select Filo in the app picker. Discord shows the commands available in that context. Run `/core help` to browse Filo's categories.

Discord marks the options that a command requires and suggests the rest as you type. These guides write each option as `name: value`, for example `reason: Spam`.

## Common commands {#common}

| Command | What it does |
| --- | --- |
| `/core help` | Opens help and the command categories. |
| `/setup` | Opens the server configuration menu. |
| `/core ping` | Checks whether Filo is responding. |
| `/core support` | Shows how to get help. |
| `/core status` | Shows the status of the service. |
| `/core invite` | Gives you the link to invite Filo to another server. |

## Settings {#settings}

Each module has a guide with its options.

| Command | What it sets up |
| --- | --- |
| `/setup` | [Language](server-language.md), [reports](../moderation/reports.md), [auto moderation](../moderation/auto-moderation.md), and [command access](#access) |
| `/welcomes` | [Welcome message and role](../essentials/welcome-messages.md) |
| `/farewells` | [Farewell message](../community/farewell-messages.md) |
| `/member-counter` | [Member counter](../community/member-counter.md) |
| `/logging` | [Audit logs](../moderation/audit-logging.md) |
| `/anti-scam-links`, `/anti-external-links`, `/anti-invites`, `/anti-bad-words`, `/anti-mass-mentions`, `/anti-repeated-text`, and `/anti-spam` | [Message filters](../moderation/message-filters.md) |
| `/anti-evasion` | [Mute evasion](../moderation/mute-evasion.md) |
| `/core roles` | [Muted role](../moderation/muted-role.md) and [Filo permissions](filo-permissions.md) |
| `/core moderation` | [Sanction notifications](../moderation/dm-notifications.md) |

> The earlier commands `/language`, `/reports`, `/commands`, and `/auto-moderation` now point to `/setup`.

## Moderation {#moderation}

| Command | What it does |
| --- | --- |
| `/warn` and `/unwarn` | Records or removes a warning. |
| `/mute`, `/tempmute`, and `/unmute` | Gives or removes the muted role. |
| `/timeout` and `/untimeout` | Applies or removes a Discord timeout. |
| `/kick` and `/softban` | Removes a member, who can join again. |
| `/ban`, `/tempban`, and `/unban` | Applies or removes a ban. |
| `/history` and `/case` | Shows past sanctions and corrects a reason. |
| `/report` | Sends a report to your moderation team. |

[Sanctions and cases](../moderation/sanctions.md) explains the options and the permissions.

## Server management {#management}

| Command | What it does |
| --- | --- |
| `/role add` and `/role remove` | Gives a role to a member or removes it. |
| `/role info` | Shows the details of a role. |
| `/nickname` | Changes a member's nickname. |
| `/channel messages` | Pins, unpins, or purges messages. |
| `/channel cooldown` | Sets or resets slow mode, up to 6 hours. |
| `/channel invite` | Creates an invitation with your own limits. |
| `/channel nsfw` | Turns the age restriction on or off. |
| `/channel info` and `/server` | Shows the details of a channel or the server. |
| `/news` | [Follows a news channel](../community/news.md). |

To give a role, it must sit below your highest role and below Filo's.

## Community and fun {#community}

| For | Commands |
| --- | --- |
| Conversation | `/poll`, `/say`, `/8ball`, `/joke`, `/love`, `/meme`, and `/owoify` |
| Profiles | `/profile` and `/avatar` |
| Credits | `/daily`, `/credits`, and `/pay` |
| Chance | `/coinflip`, `/random-number`, and `/random-color` |
| Anime | `/anime`, `/manga`, `/interaction`, and `/reaction` |
| Animals | `/birds`, `/mammals`, and `/reptiles` |
| Game statistics | `/csgo`, `/fortnite`, `/lol`, `/osu`, and `/r6s` |
| Other games | `/minecraft` and `/fortnite-store` |
| Tools | `/weather`, `/lyrics`, `/ascii`, `/binary`, `/morse`, and `/shorten` |

`/daily` gives you between 100 and 200 credits every 24 hours. Add a member to give the reward to them. `/poll` accepts from 2 to 9 answers.

## Use the context menus {#context-menus}

Open the menu on a member or a message, then choose **Apps**. You can moderate or report them, pin a message, or open an avatar without writing a command.

## Manage command access {#access}

Open `/setup` and choose **Community modules → Commands**. Select the action to disable commands or categories and pick from the list offered. The selector excludes Core, Settings, Private, and Developer commands. To restore access, reopen the module and choose the matching enable action.

When someone uses a disabled command, Filo explains why it does not run:

```discord-message
channel: general
messages:
  - by: User
    command: /meme
    embed:
      color: error
      text: 🔴 The **meme** command has been disabled by the Guild Administrators.
```

> [!TIP]
> To allow a command in some channels or for some roles only, use Discord's own settings in **Server Settings → Integrations → Filo**.

[Command settings in the Filo Wiki](https://wiki.filobot.xyz/en/modules/commands/disable)
