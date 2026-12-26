---
icon: KeyRound
---

# Roles and permissions

Give your team access to setup and check that Filo can reach the members, roles, and channels it works with.

## Who can open setup? {#setup-access}

The `/setup` command and every module command accept members with the Discord **Administrator** permission or the **ADMINISTRATOR** permission assigned through Filo's role system.

If you prefer not to hand out Discord permissions, give a role only the Filo permissions it needs, such as warning members or approving reports. [Assign Filo permissions to a role](../reference/filo-permissions.md)

## Check the role order {#role-order}

Open **Server Settings → Roles** in Discord. Place Filo's highest role above the roles it must manage or moderate. Members whose highest role is level with Filo's or above it remain outside its reach.

The same rule applies to your team. A moderator cannot act on someone whose highest role is level with their own or above it.

> [!IMPORTANT]
> A new server role starts at the bottom of the list. After you create a staff role, check the order again.

## Check the destination channel {#channel-access}

A channel can override the permissions of Filo's role. Open the channel's **Permissions** settings and compare them with this table.

| Task | What Filo needs |
| --- | --- |
| Welcome and farewell messages | **View Channel** and **Send Messages**, plus **Embed Links** for embeds |
| Welcome role and `/role` | **Manage Roles** |
| Message filters | **View Channel**, **Send Messages**, **Embed Links**, **Use External Emojis**, and **Manage Messages** |
| Audit logs | **Manage Webhooks** in the log channel |
| Reports | **View Channel**, **Send Messages**, **Embed Links**, and **Read Message History** |
| Member counter | **View Channel**, **Connect**, and **Manage Channels** in the voice channel |
| Muted role | **Manage Roles** and **Manage Channels** |
| Kicks, bans, and timeouts | **Kick Members**, **Ban Members**, and **Moderate Members** |

For welcome roles, choose a role below Filo's highest role. Integration-managed roles and the default `@everyone` role cannot be assigned as welcome roles.

[Welcome role permissions in the Filo Wiki](https://wiki.filobot.xyz/en/modules/welcomes/role)
