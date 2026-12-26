---
icon: Rocket
---

# Getting started

Invite Filo to your Discord server, choose the language it speaks, and turn on your first module.

## Invite Filo {#invite}

1. Open the [Filo invitation](https://filo.gg/invite) with the Discord account you use to manage your server.
2. Select the server and continue.
3. Review the permissions that Filo requests. Keep the ones for the modules you plan to use.
4. Authorize Filo and complete the captcha if Discord shows one.

Discord creates a role named **Filo** that holds the permissions you kept. If you remove one now, you can grant it later from **Server Settings → Roles**.

> To invite Filo, own the server or use an account with **Manage Server** or **Administrator**. Only eligible servers appear in the list.

## Open the setup menu {#setup}

In a channel where Filo can reply, send this command. You need the Discord **Administrator** permission or [Filo's own Administrator permission](../reference/filo-permissions.md).

```discord
/setup
```

The menu groups its modules into two categories:

| Category | Modules |
| --- | --- |
| Community | Commands, Language, and Reports |
| Moderation | Auto Moderation |

The menu stays active for 14 minutes. If you open a new one, the previous one stops working.

> [!TIP]
> Welcome messages, logs, and message filters have their own commands, such as `/welcomes` and `/anti-spam`. Each guide shows the ones it needs.

## Choose a server language {#language}

1. Select **Community modules**, then **Language**.
2. Open the configuration and select your community's language.
3. View the module settings to confirm the language name and code.

[Change or reset the server language](../reference/server-language.md)

## Try your first command {#first-command}

Send `/core help` to browse the command categories. Then turn on a module. This is how Filo answers when you enable the welcome message:

```discord-message
channel: staff
messages:
  - by: User
    command: /welcomes enable
    embed:
      color: main
      text: |
        ✅ The **welcomes** module has been successfully enabled.

        **TIP**: Set the welcome channel by executing this command: **/welcomes channel**.
```

## Where to go next {#next-steps}

- [Check roles and permissions](permissions.md) so your team and Filo can do their jobs.
- [Greet new members](welcome-messages.md) with a message and a role.
- [Filter messages](../moderation/message-filters.md) to stop spam, scams, and unwanted links.
- [Record server events](../moderation/audit-logging.md) in a private channel.
