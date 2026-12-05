---
icon: KeyRound
---

# Roles and permissions

Give your team access to setup and check which members Filo can moderate.

## Who can open setup? {#setup-access}

The `/setup` command accepts members with the Discord **Administrator** permission or the **ADMINISTRATOR** permission assigned through Filo's role system.

## Check the role order {#role-order}

Open **Server Settings → Roles** in Discord. Place Filo's highest role above the roles it must manage or moderate. Members above it in the role list remain outside its reach.

## Check the destination channel {#channel-access}

Check Filo's permissions on the channel where it will work. A plain welcome message needs **View Channel** and **Send Messages**. An embedded welcome also needs **Embed Links**. For audit logs, grant **Manage Webhooks** on the log channel.

For welcome roles, give Filo **Manage Roles** and choose a role below its highest role. Integration-managed roles and the default `@everyone` role cannot be assigned as welcome roles.

[Welcome role permissions in the Filo Wiki](https://wiki.filobot.xyz/en/modules/welcomes/role)
