# Welcomes

This guide describes an earlier version of Filo.

## About the module {#about-the-module}

This module will allow you to send a welcome message to the new members of the server.

> We recommend using this module if you manage a community.

## Getting Started {#getting-started}

Before proceeding with this article, you must take into account a series of elements that can influence when you are going to carry out any action described on this page:

- Filo requires the following advanced permissions: `VIEW_CHANNEL`, `SEND_MESSAGES` and `EMBED_LINKS`.

- Filo requires the following basic permission: `VIEW_CHANNEL`.

- You need `ADMINISTRATOR` permission to perform most of the actions in this article.

## Module exceptions {#module-exceptions}

This module has exceptions, which means that it won't work if some of the requirements mentioned below are met:

- If Filo doesn't have `VIEW_CHANNEL`, `SEND_MESSAGES` and `EMBED_LINKS` permissions. **^1^**

**^1^** If this requirement is met, the module settings will be reset.

## Steps to enable the module {#steps-to-enable-the-module}

### Step 1: Enable the module {#step-1-enable-the-module}

To enable the module you must execute the following command: /welcomes enable `module:Welcome message`.

**Example**: /welcomes enable `module:Welcome message`.

## Steps to disable the module {#steps-to-disable-the-module}

### Step 1: Disable the module {#step-1-disable-the-module}

To disable the module you must execute the following command: /welcomes disable `module:Welcome message`.

**Example**: /welcomes disable `module:Welcome message`.

## Steps to set the welcomes channel {#steps-to-set-the-welcomes-channel}

### Step 1: Set the welcomes channel {#step-1-set-the-welcomes-channel}

To set the welcomes channel you must execute the following command: /welcomes channel `channel:<#Channel/Channel ID>`.

> Don't include `<>` when you're running the command.

**Example**: /welcomes channel `channel:#welcomes`.

## Steps to set the welcome message {#steps-to-set-the-welcome-message}

### Step 1: Set the welcome message {#step-1-set-the-welcome-message}

To set the welcomes channel you must execute the following command: /welcomes message.

> You'll have **1 minute** to perform this action.

**Example**: /welcomes message.

> You can set variables in the welcome message. You can find a list of all variables by **[clicking here](welcomes/variables.md)**.

> ``md
> Welcome {{@user}} to the server **{{server.name}}**! 😉
> Thanks to you we are **{{server.members}}** total members! 🎉
> ``
> **Message code**
>
> Welcome @DiscordUser to the server **Awesome Server**! 😉
> Thanks to you we are **123,456** total members! 🎉
>
> **Result message**

## Steps to set the message type {#steps-to-set-the-message-type}

### Step 1: Set the message type {#step-1-set-the-message-type}

To set the message type you must execute the following command: /welcomes type `type:<Normal/Embed>`.

> Don't include `<>` when you're running the command.

**Example**: /welcomes type `type:Embed`.

> If users have disabled the display of embeds, they won't see the welcome message.

## Steps to reset module settings {#steps-to-reset-module-settings}

### Step 1: Reset the module settings {#step-1-reset-the-module-settings}

To reset the module settings you must execute the following command: /welcomes reset.

**Example**: /welcomes reset.

> You'll be forced to confirm the action you are about to take. Once you have confirmed the action, you won't be able to recover the previous data.
