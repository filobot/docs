---
icon: Link2Off
---

# External links

Allow only the links you trust and stop the rest.

## Turn it on {#enable}

```discord
/anti-external-links enable
```

Once enabled, the filter stops every link except those from Discord and Filo. Add the sites your community uses before you announce it.

## Allow a site {#allow}

Add up to 100 links. Each one must start with `https://` and can have between 3 and 200 characters. Use `*` to cover several addresses at once.

| To allow | Add |
| --- | --- |
| One page | `https://example.com/rules` |
| Every page of one subdomain | `https://wiki.example.com/*` |
| Every page of a site and its subdomains | `https://*.example.com/*` |

Without `/*` at the end, Filo allows only that exact page.

```discord-message
channel: staff
messages:
  - by: User
    command: /anti-external-links link
    embed:
      color: main
      text: ✅ You have added the **https://example.com/rules** link to the list of ignored links.
```

To remove a site, run the same command with `action: Remove`.

## Discord and Filo links {#discord-and-filo}

These links have their own switches, so you cannot add their domains to the list.

```discord
/anti-external-links discord action: Disable
/anti-external-links filo action: Disable
```

After you disable a switch, the filter stops those links too. To stop only invitations to other servers, use the [invites filter](invites.md) instead.

## Exceptions {#exceptions}

You can also exempt a whole channel or role with `/anti-external-links channel` and `/anti-external-links role`. For example, exempt a channel where members share their projects. [How exceptions and actions work](../message-filters.md#exceptions)

[Anti External Links in the Filo Wiki](https://wiki.filobot.xyz/en/modules/anti-external-links)
