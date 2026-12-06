# Sources for the Filo guides

The archived wiki covers invitations and server modules. The current edition groups these guides by task and shares each article path across languages. [Archived wiki](../en-US/legacy/) · [Original source revision](https://github.com/filobot/docs/tree/50b25e2bd91840d92d11718b2309d3ee892285eb)

On December 2, 2026, the Discord instructions were checked against the command handlers and setup screens in [this revision of the bot](https://github.com/filobot/filo/tree/ff06156348884e44223ead80eba3e14b35f593d4).

| Article | Historical source | What was verified |
| --- | --- | --- |
| `getting-started` | [Invite Filo](../en-US/legacy/getting-started/invite.md) | Retained the server selection and invitation requirements and added the current setup wizard. |
| `permissions` | [Invite Filo](../en-US/legacy/getting-started/invite.md) and [Welcome Role](../en-US/legacy/modules/welcomes/role.md) | Distinguished the inviter’s account, the management permission needed to open the wizard and Filo’s channel permissions. The welcome handler checks role hierarchy and excludes @everyone and integration roles. |
| `welcome-messages` | [Welcomes](../en-US/legacy/modules/welcomes.md), [Variables](../en-US/legacy/modules/welcomes/variables.md) and [Welcome Role](../en-US/legacy/modules/welcomes/role.md) | The welcome subcommands still work. The wiki allowed one minute to send the message. The handler waits 120 seconds. The guide uses two variables implemented by the welcome module. |
| `auto-moderation` | [Auto Moderation](../en-US/legacy/modules/auto-moderation.md) | The old command now directs users to /setup. The wizard configures conditions, sanctions and role exceptions. |
| `reports` | [Reports](../en-US/legacy/modules/reports.md) | The old /reports command directs users to /setup. The wiki listed Manage Webhooks. The current report selector checks View Channel, Send Messages, Embed Links and Read Message History. It requires separate destinations for each report type and for logging. |
| `audit-logging` | [Logging](../en-US/legacy/modules/logging.md) | The /logging command manages each event separately. The destination must be a server text channel and the bot checks Manage Webhooks. |
| `commands` | [Commands](../en-US/legacy/modules/commands.md) and [Disable commands](../en-US/legacy/modules/commands/disable.md) | The wiki suggested disabling ping or the Core category. The /setup selector excludes Core, Settings, Private and Developer. The ping command remains a valid example. |
| `server-language` | [Language](../en-US/legacy/modules/language.md) | The /setup language module handles the former /language select and /language reset actions. Its settings screen displays the regional code and language name. |
