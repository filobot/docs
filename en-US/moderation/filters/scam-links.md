---
icon: Fish
---

# Scam links

Stop links to phishing and scam sites before someone in your server opens them.

## Turn it on {#enable}

```discord
/anti-scam-links enable
```

Filo compares every link with a list of known scam domains. The list updates on its own, so you don't need to add anything.

```discord-message
channel: general
messages:
  - author: Zed
    text: "Free Nitro for everyone, claim yours here: free-nitro.example"
  - embed:
      color: warn
      text: ✅ **[Zed](#)** (123456789012345678) has been warned from the guild.
      fields:
        - name: Case ID
          value: "#12"
        - name: Reason
          value: The message you have sent contains a scam link.
```

## Choose a stronger action {#action}

Accounts that post scam links are often stolen. A **Softban** removes the account together with its recent messages, and the owner can come back after recovering it.

```discord
/anti-scam-links action action: Softban
```

## Exceptions {#exceptions}

Use `/anti-scam-links channel` and `/anti-scam-links role` to exempt a channel or a role. A private staff channel where you review scams is a good candidate. [How exceptions work](../message-filters.md#exceptions)

> [!IMPORTANT]
> No list contains every scam. Remind your members to check a link before signing in, and [open reports](../reports.md) so they can tell you about new ones.

[Anti Scam Links in the Filo Wiki](https://wiki.filobot.xyz/en/modules/anti-scam-links)
