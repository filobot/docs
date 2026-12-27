# Sources for the Filo guides

The archived wiki covers invitations and server modules. The current edition groups these guides by task and shares each article path across languages. [Archived wiki](../en-US/legacy/) · [Original source revision](https://github.com/filobot/docs/tree/50b25e2bd91840d92d11718b2309d3ee892285eb)

On December 25, 2026, the Discord instructions were checked against the command handlers and setup screens in [this revision of the bot](https://github.com/filobot/filo/tree/ff06156348884e44223ead80eba3e14b35f593d4).

| Article | Historical source | What was verified |
| --- | --- | --- |
| `essentials/getting-started` | [Invite Filo](../en-US/legacy/getting-started/invite.md) and [Home](../en-US/legacy/home.md) | Retained the server selection and invitation requirements and added the current setup wizard. |
| `essentials/permissions` | [Invite Filo](../en-US/legacy/getting-started/invite.md) and [Welcome Role](../en-US/legacy/modules/welcomes/role.md) | Distinguished the inviter’s account, the management permission needed to open the wizard and Filo’s channel permissions. The welcome handler checks role hierarchy and excludes @everyone and integration roles. |
| `essentials/welcome-messages` | [Welcomes](../en-US/legacy/modules/welcomes.md) and [Welcome Role](../en-US/legacy/modules/welcomes/role.md) | The welcome subcommands still work. The wiki allowed one minute to send the message. The handler waits 120 seconds. |
| `community/farewell-messages` | [Farewells](../en-US/legacy/modules/farewells.md) | The farewell subcommands and the same 120-second wait. |
| `community/message-variables` | [Welcome variables](../en-US/legacy/modules/welcomes/variables.md) and [Farewell variables](../en-US/legacy/modules/farewells/variables.md) | Lists only variables implemented by both modules. Two historical server variables were left out because their output did not match their description. |
| `community/member-counter` | [Member Counter](../en-US/legacy/modules/member-counter.md) and [Counter name](../en-US/legacy/modules/member-counter/nickname.md) | Channel types, the name variable and the length that the module accepts when it renames the channel. |
| `community/news` | None | New guide. The /news follow handler checks Manage Webhooks for the member and for Filo. |
| `moderation/message-filters` | [Actions](../en-US/legacy/modules/actions-list.md) | New overview of the seven filters. The actions, their times and the exceptions were checked in each handler. |
| `moderation/filters/scam-links` | [Anti Scam Links](../en-US/legacy/modules/anti-scam-links.md) | Commands and default settings. |
| `moderation/filters/external-links` | [Anti External Links](../en-US/legacy/modules/anti-external-links.md) | The wildcard table was rewritten from the matching code, which also covers subdomains. |
| `moderation/filters/invites` | [Anti Invites](../en-US/legacy/modules/anti-invites.md) | Commands, allowed servers and default settings. |
| `moderation/filters/bad-words` | [Anti Bad Words](../en-US/legacy/modules/anti-bad-words.md) | Commands, word limits and wildcards. |
| `moderation/filters/mass-mentions` | [Anti Mass Mentions](../en-US/legacy/modules/anti-mass-mentions.md) | The amount and what counts as a mention. |
| `moderation/filters/repeated-text` | [Anti Repeated Text](../en-US/legacy/modules/anti-repeated-text.md) | The amount and what counts as repeated text. |
| `moderation/filters/spam` | [Anti Spam](../en-US/legacy/modules/anti-spam.md) | The number of messages. The time option is not described because the handler uses a fixed interval. |
| `moderation/auto-moderation` | [Auto Moderation](../en-US/legacy/modules/auto-moderation.md) | The old command now directs users to /setup. The wizard configures conditions, sanctions and role exceptions. A sanction that a level counts does not count again. |
| `moderation/sanctions` | None | New guide. Options, permissions, limits and hierarchy checks of each sanction command. |
| `moderation/muted-role` | [Guild](../en-US/legacy/modules/guild.md) and [Muted Role](../en-US/legacy/modules/guild/muted.md) | The /core roles handler and the permissions applied to existing and new channels. |
| `moderation/mute-evasion` | [Anti Evasion](../en-US/legacy/modules/anti-evasion.md) | The actions, their times and when the handler runs. |
| `moderation/dm-notifications` | [Moderation Parameters](../en-US/legacy/modules/moderation-parameters.md) and [DM Notifications](../en-US/legacy/modules/moderation-parameters/dm-notifications.md) | The /core moderation handler and the silent option of the sanction commands. |
| `moderation/reports` | [Reports](../en-US/legacy/modules/reports.md) | The old /reports command directs users to /setup. The wiki listed Manage Webhooks. The current report selector checks View Channel, Send Messages, Embed Links and Read Message History. It requires separate destinations for each report type and for logging. |
| `moderation/audit-logging` | [Logging](../en-US/legacy/modules/logging.md) | The /logging command manages each event separately. The destination must be a server text channel and the bot checks Manage Webhooks. |
| `reference/commands` | [Commands](../en-US/legacy/modules/commands.md) and [Disable commands](../en-US/legacy/modules/commands/disable.md) | The wiki suggested disabling ping or the Core category. The /setup selector excludes Core, Settings, Private and Developer. Developer and private commands are not listed. |
| `reference/filo-permissions` | [Roles](../en-US/legacy/modules/guild/role.md) and [Preset packages](../en-US/legacy/modules/guild/role/preset-packages.md) | Each permission was matched with the handler that checks it. The preset numbers were decoded to describe them. |
| `reference/server-language` | [Language](../en-US/legacy/modules/language.md) | The /setup language module handles the former /language select and /language reset actions. Its settings screen displays the regional code and language name. |
| `reference/troubleshooting` | [Errors](../en-US/legacy/topics/errors.md) | The current replies in the [published English texts](https://github.com/filobot/translate). |
| `reference/access-denied` | [Cloudflare](../en-US/legacy/topics/cloudflare.md) | Adapted from the wiki. The limits belong to the website and API and cannot be checked in the bot. The appeal link now opens filo.gg/appeal. |

Messages shown in `discord-message` blocks use Filo's published English texts, with invented names in place of the variables. [English texts](https://github.com/filobot/translate/tree/filo/stable/en-US)

The Spanish guides quote Filo's Spanish texts. The Traditional Chinese guides keep the English ones, because Filo has no texts in that language yet.
