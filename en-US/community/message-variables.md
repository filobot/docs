---
icon: Braces
---

# Message variables

Look up the variables that Filo replaces with the member's and server's details in welcome and farewell messages.

## How variables work {#how-they-work}

Write the variable with its double braces anywhere in the message. Filo replaces it when a member joins or leaves.

```text
{{@user}}, you are member number {{server.members}} of {{server.name}}!
```

```discord-message
channel: welcome
messages:
  - text: "<@Zed>, you are member number 1,284 of Night Owls!"
```

If the server does not have that detail, such as a banner or a vanity address, Filo leaves the space empty. A variable written with a typo stays in the message as you typed it.

## Member {#member}

| Variable | What it shows | Example |
| --- | --- | --- |
| `{{@user}}` | Mention | `@Zed` |
| `{{user.name}}` | Username | `zed` |
| `{{user.tag}}` | Username with its discriminator, if it has one | `zed` |
| `{{user.discriminator}}` | Discriminator | `0` |
| `{{user.id}}` | User ID | `123456789012345678` |
| `{{user.registrationDate}}` | Date the account was created | `05/13/2021 @ 00:00 (5 years ago)` |
| `{{user.url}}` | Link to the profile | `https://discord.com/users/…` |
| `{{user.avatar}}` | Avatar ID | `a_1b2c3d` |
| `{{user.avatarURL}}` | Link to the avatar | `https://cdn.discordapp.com/avatars/…` |

> Most Discord accounts no longer have a discriminator. For them, `{{user.name}}` and `{{user.tag}}` can look the same.

## Server {#server}

| Variable | What it shows | Example |
| --- | --- | --- |
| `{{server.name}}` or `{{server}}` | Server name | `Night Owls` |
| `{{server.id}}` | Server ID | `123456789012345678` |
| `{{server.description}}` | Server description | `A place for late gamers` |
| `{{server.members}}` | Member count with separators | `1,284` |
| `{{server.memberCount}}` | Member count without separators | `1284` |
| `{{@server.owner}}` | Mention of the owner | `@User` |
| `{{server.ownerID}}` | User ID of the owner | `123456789012345678` |
| `{{server.creationDate}}` | Date the server was created | `05/13/2021 @ 00:00 (5 years ago)` |
| `{{server.language}}` | Preferred language in Discord | `en-US` |
| `{{server.vanityURL}}` | Vanity invitation | `https://discord.gg/…` |
| `{{server.vanityCode}}` | Code of the vanity invitation | `night-owls` |

> In servers with 1,000 members or more, the two owner variables show a protected notice instead of the owner.

Dates use Discord's own format, so each reader sees them in their time zone and language.

## Boosts and safety {#boosts-and-safety}

| Variable | What it shows | Example |
| --- | --- | --- |
| `{{server.premiumTier}}` | Boost level | `Tier 1` |
| `{{server.premiumSubscriptions}}` | Boosts with separators | `1,024` |
| `{{server.premiumSubscriptionCount}}` | Boosts without separators | `1024` |
| `{{server.verificationLevel}}` | Verification level | `Medium` |
| `{{server.explicitContentFilter}}` | Sensitive content filter | `All members` |
| `{{server.nsfwLevel}}` | Age-restriction level | `None` |

## Channels {#channels}

Each channel has one variable that mentions it and another that shows its ID.

| Channel | Mention | ID |
| --- | --- | --- |
| Rules | `{{server.rulesChannel}}` | `{{server.rulesChannelID}}` |
| System messages | `{{server.systemChannel}}` | `{{server.systemChannelID}}` |
| Community updates | `{{server.publicUpdatesChannel}}` | `{{server.publicUpdatesChannelID}}` |
| Inactive voice channel | `{{server.afkChannel}}` | `{{server.afkChannelID}}` |

`{{server.afkTimeout}}` shows how many seconds pass before Discord moves an inactive member.

## Images {#images}

| Image | Link | ID |
| --- | --- | --- |
| Icon | `{{server.iconURL}}` | `{{server.icon}}` |
| Banner | `{{server.bannerURL}}` | `{{server.banner}}` |
| Invite background | `{{server.inviteSplashURL}}` | `{{server.inviteSplash}}` |
| Discovery image | `{{server.discoverySplashURL}}` | `{{server.discoverySplash}}` |

[Variables in the Filo Wiki](https://wiki.filobot.xyz/en/modules/welcomes/variables)
