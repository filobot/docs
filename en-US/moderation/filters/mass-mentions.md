---
icon: AtSign
---

# Mass mentions

Stop messages that mention many people at once.

## Turn it on {#enable}

```discord
/anti-mass-mentions enable
```

## Set the limit {#limit}

By default, a message can mention up to 3 people. The filter acts on the fourth. Choose a limit between 2 and 60.

```discord-message
channel: staff
messages:
  - by: User
    command: /anti-mass-mentions threshold
    embed:
      color: main
      text: ✅ You have set **5** allowed mentions.
```

Filo counts each person once, even if the message mentions them several times. It does not count bots or the author's own name.

> This filter counts people, not roles. To stop `@everyone` and role mentions, remove **Mention @everyone, @here, and All Roles** from your members in Discord's role settings.

## Exceptions {#exceptions}

Use `/anti-mass-mentions channel` and `/anti-mass-mentions role` to exempt a channel or a role, such as an event channel where hosts mention every participant. [How exceptions and actions work](../message-filters.md#exceptions)

[Anti Mass Mentions in the Filo Wiki](https://wiki.filobot.xyz/en/modules/anti-mass-mentions)
