---
icon: MailX
---

# Invites

Stop invitations to other Discord servers and choose which servers are welcome.

## Turn it on {#enable}

```discord
/anti-invites enable
```

Invitations to your own server always pass. Filo also ignores invitations to official Discord servers and to Filo's server until you say otherwise. Expired and invalid invitations count as invitations to another server.

```discord-message
channel: general
messages:
  - author: Zed
    text: Join my server! discord.gg/example
  - embed:
      color: warn
      text: ✅ **[Zed](#)** (123456789012345678) has been warned from the guild.
      fields:
        - name: Case ID
          value: "#13"
        - name: Reason
          value: The message you have sent contains a guild invite.
```

## Allow a server {#allow}

Add up to 100 servers by their ID. To copy it, turn on **Developer Mode** in Discord's advanced settings, then open the menu on the server's name and select **Copy Server ID**.

```discord
/anti-invites guild action: Add guild: 123456789012345678
```

## Official servers {#official-servers}

Change what happens with invitations to official servers:

```discord
/anti-invites discord action: Disable
/anti-invites filo action: Disable
```

After you disable a switch, the filter stops those invitations too.

## Exceptions {#exceptions}

Use `/anti-invites channel` to exempt a partners or self-promotion channel, and `/anti-invites role` to exempt a role. [How exceptions and actions work](../message-filters.md#exceptions)

[Anti Invites in the Filo Wiki](https://wiki.filobot.xyz/en/modules/anti-invites)
