---
icon: Mail
---

# Sanction notifications

See what a member receives by direct message when your team sanctions them.

## What the member receives {#message}

Filo sends the reason and the case number, so the member knows what happened.

```discord-message
embed:
  color: warn
  title: ⚠️ You have been warned from the Night Owls guild!
  text: You have received this notification because you have been warned from the **Night Owls** guild.
  fields:
    - name: Responsible
      value: "**[User](#)** (234567890123456789)"
    - name: Case ID
      value: "#15"
    - name: Reason
      value: Advertising in general
```

If the member closed their direct messages or left the server, Discord does not deliver the notification. The sanction still applies.

## Skip one notification {#silent}

Add `silent: Yes` to the command:

```discord
/warn user: @Zed reason: Advertising in general silent: Yes
```

## Change the server setting {#setting}

Notifications are on by default. This command changes the setting for the server:

```discord
/core moderation dm-notifications action: Disable
```

> [!IMPORTANT]
> Test the setting with a second account before you rely on it. If a notification still arrives, turn notifications back on and use `silent: Yes` in each command.

[DM notifications in the Filo Wiki](https://wiki.filobot.xyz/en/modules/moderation-parameters/dm-notifications)
