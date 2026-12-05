# Setup a Role

This guide describes an earlier version of Filo.

## About the module {#about-the-module}

This module will allow you to configure the properties and permissions of a role in Filo.

## Getting Started {#getting-started}

Before proceeding with this article, you must take into account a series of elements that can influence when you are going to carry out any action described on this page:

- Filo requires the following basic permission: `VIEW_CHANNEL`.

- You need `ADMINISTRATOR` permission to perform most of the actions in this article.

## Steps to configure role permissions {#steps-to-configure-role-permissions}

Configuring the permissions of a role will allow you to make more flexible the permissions that you grant on the server to a specific role.

### Steps to set the permissions bitfield to a role {#steps-to-set-the-permissions-bitfield-to-a-role}

### Step 1: Set the permissions bitfield to a role {#step-1-set-the-permissions-bitfield-to-a-role}

To set the permissions bitfield to a role you must execute the following command: /core roles permissions `role:<@Role/Role ID>` `permission:<Bitfield>`.

> Don't include `<>` when you're running the command.

> You can view Filo's permissions calculator by **[clicking here](https://filobot.xyz/calculator)**.

**Example**: /core roles permissions `role:@Moderators` `permission:147443`.

> You can check our Preset Permission Packages by **[clicking here](role/preset-packages.md)**.

## Steps to reset module settings {#steps-to-reset-module-settings}

### Step 1: Reset the module settings {#step-1-reset-the-module-settings}

To reset the module settings you must execute the following command: /core roles reset.

**Example**: /core roles reset.

> You'll be forced to confirm the action you are about to take. Once you have confirmed the action, you won't be able to recover the previous data.
