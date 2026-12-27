---
icon: DoorClosed
---

# Mute evasion

Ban members who leave your server while they are muted to escape the sanction.

## Turn it on {#enable}

```discord
/anti-evasion enable
```

The module acts when someone leaves and their latest sanction is a mute or temporary mute that is still active. It does not check timeouts, because Discord keeps them when a member comes back.

## Choose the ban {#action}

By default, Filo applies a temporary ban of 24 hours. You can choose another time from 1 minute to 31 days, or a ban without an end date.

```discord
/anti-evasion action action: Temporary ban time: 3d
```

```discord-message
channel: staff
messages:
  - by: User
    command: /anti-evasion action
    embed:
      color: main
      text: ✅ You have set the **temporary ban** action for the **anti evasion** module.
```

Both bans delete the member's messages from the last 7 days. Filo needs **Ban Members**.

## Review the settings {#review}

Run `/anti-evasion view` to check the action, `/anti-evasion disable` to pause the module, and `/anti-evasion reset` to delete its settings.

> The ban appears in the member's history with the reason "The user has left the guild to evade an active sanction."

[Anti Evasion in the Filo Wiki](https://wiki.filobot.xyz/en/modules/anti-evasion)
