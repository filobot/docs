# Anti Invites

This guide describes an earlier version of Filo.

## About the module {#about-the-module}

This module will sanction users who spam invitations from servers other than yours.

> We recommend using this module if you manage a community.

## Getting Started {#getting-started}

Before proceeding with this article, you must take into account a series of elements that can influence when you are going to carry out any action described on this page:

- Filo requires the following advanced permissions: `VIEW_CHANNEL`, `SEND_MESSAGES`, `EMBED_LINKS` and `MANAGE_MESSAGES`.

- You need `ADMINISTRATOR` permission to perform most of the actions in this article.

## Module exceptions {#module-exceptions}

This module has exceptions, which means that it won't work if some of the requirements mentioned below are met:

- If Filo doesn't have `VIEW_CHANNEL`, `SEND_MESSAGES`, `EMBED_LINKS` and `MANAGE_MESSAGES` permissions. **^1^**

- If the user has the `ADMINISTRATOR` permission. **^2^**

- If the user has the `MANAGE_GUILD` permission. **^2^**

- If the user has the `EVADE_SANCTIONS` permission. **^2^**

- If the position of the Filo's roles are lower than the user roles. **^2^**

- If the position of the Filo's roles are equal to the user roles. **^2^**

**^1^** If this requirement is met, the module settings will be reset.

**^2^** If this or some of the requirements are met, the module won't work.

## Steps to enable the module {#steps-to-enable-the-module}

### Step 1: Enable the module {#step-1-enable-the-module}

To enable the module you must execute the following command: /anti-invites enable.

**Example**: /anti-invites enable.

> This module can be supplemented with the **[Auto Moderation](auto-moderation.md)** module.

## Steps to disable the module {#steps-to-disable-the-module}

### Step 1: Disable the module {#step-1-disable-the-module}

To disable the module you must execute the following command: /anti-invites disable.

**Example**: /anti-invites disable.

## Steps to enable Filo server bypass {#steps-to-enable-filo-server-bypass}

### Step 1: Enable Filo server bypass {#step-1-enable-filo-server-bypass}

To enable filo server bypass you must execute the following command: /anti-invites filo `action:Enable`.

**Example**: /anti-invites filo `action:Enable`.

## Steps to disable Filo server bypass {#steps-to-disable-filo-server-bypass}

### Step 1: Disable Filo server bypass {#step-1-disable-filo-server-bypass}

To disable filo server bypass you must execute the following command: /anti-invites filo `action:Disable`.

**Example**: /anti-invites filo `action:Disable`.

## Steps to enable Discord official servers bypass {#steps-to-enable-discord-official-servers-bypass}

### Step 1: Enable Discord official servers bypass {#step-1-enable-discord-official-servers-bypass}

To enable discord official servers bypass you must execute the following command: /anti-invites discord `action:Enable`.

**Example**: /anti-invites discord `action:Enable`.

## Steps to disable Discord official servers bypass {#steps-to-disable-discord-official-servers-bypass}

### Step 1: Disable Discord official servers bypass {#step-1-disable-discord-official-servers-bypass}

To disable discord official servers bypass you must execute the following command: /anti-invites discord `action:Disable`.

**Example**: /anti-invites discord `action:Disable`.

## Steps to set a sanction {#steps-to-set-a-sanction}

### Step 1: Set a sanction {#step-1-set-a-sanction}

To set a sanction you must execute the following command: /anti-invites action `action:<Action>`.

> Don't include `<>` when you're running the command.

> You can see a full list of actions that Filo supports by **[clicking here](actions-list.md)**.

**Example**: /anti-invites action `action:Temporarily mute the user` `time:1h`.

## Steps to add a server to the allowed list {#steps-to-add-a-server-to-the-allowed-list}

### Step 1: Add a server to the allowed list {#step-1-add-a-server-to-the-allowed-list}

To add a server to the allowed list you must execute the following command: /anti-invites guild `action:Add` `guild:<Server ID>`.

> Don't include `<>` when you're running the command.

**Example**: /anti-invites guild `action:Add` `guild:123456789123456789`.

> Check out this article from the Discord support center by **[clicking here](https://support.discord.com/hc/en-us/articles/206346498)**

## Steps to remove a server to the allowed list {#steps-to-remove-a-server-to-the-allowed-list}

### Step 1: Remove a server to the allowed list {#step-1-remove-a-server-to-the-allowed-list}

To remove a server to the allowed list you must execute the following command: /anti-invites guild `action:Remove` `guild:<Server ID>`.

> Don't include `<>` when you're running the command.

**Example**: /anti-invites guild `action:Remove` `guild:123456789123456789`.

> Check out this article from the Discord support center by **[clicking here](https://support.discord.com/hc/en-us/articles/206346498)**

## Steps to add a channel to the allowed list {#steps-to-add-a-channel-to-the-allowed-list}

### Step 1: Add a channel to the allowed list {#step-1-add-a-channel-to-the-allowed-list}

To add a channel to the allowed list you must execute the following command: /anti-invites channel `action:Add` `channel:<#Channel/Channel ID>`.

> Don't include `<>` when you're running the command.

**Example**: /anti-invites channel `action:Add` `channel:#spam-allowed`.

> If you add a channel to the allow list, this module will not work on that channel.

## Steps to remove a channel to the allowed list {#steps-to-remove-a-channel-to-the-allowed-list}

### Step 1: Remove a channel to the allowed list {#step-1-remove-a-channel-to-the-allowed-list}

To remove a channel to the allowed list you must execute the following command: /anti-invites channel `action:Remove` `channel:<#Channel/Channel ID>`.

> Don't include `<>` when you're running the command.

**Example**: /anti-invites channel `action:Remove` `channel:#general`.

> If you remove a channel from the allowed list, this module will work on that channel.

## Steps to add a role to the allowed list {#steps-to-add-a-role-to-the-allowed-list}

### Step 1: Add a role to the allowed list {#step-1-add-a-role-to-the-allowed-list}

To add a role to the allowed list you must execute the following command: /anti-invites role `action:Add` `role:<@Role/Role ID>`.

> Don't include `<>` when you're running the command.

**Example**: /anti-invites role `action:Add` `role:@Moderators`.

> If you add a role to the allowed list, anyone who has this role will be exempt from the operation of this module.

## Steps to remove a role to the allowed list {#steps-to-remove-a-role-to-the-allowed-list}

### Step 1: Remove a role to the allowed list {#step-1-remove-a-role-to-the-allowed-list}

To remove a role to the allowed list you must execute the following command: /anti-invites role `action:Remove` `role:<@Role/Role ID>`.

> Don't include `<>` when you're running the command.

**Example**: /anti-invites role `action:Remove` `role:@Moderators`.

> If you remove a role from the allowed list, anyone who has this role will no longer be exempt from the operation of this module.

## Steps to reset module settings {#steps-to-reset-module-settings}

### Step 1: Reset the module settings {#step-1-reset-the-module-settings}

To reset the module settings you must execute the following command: /anti-invites reset.

**Example**: /anti-invites reset.

> You'll be forced to confirm the action you are about to take. Once you have confirmed the action, you won't be able to recover the previous data.
