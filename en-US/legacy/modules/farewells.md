# Farewells

This guide describes an earlier version of Filo.

## About the module {#about-the-module}

This module will allow you to send a farewell message to the old members of the server.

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

To enable the module you must execute the following command: /farewells enable.

**Example**: /farewells enable.

## Steps to disable the module {#steps-to-disable-the-module}

### Step 1: Disable the module {#step-1-disable-the-module}

To disable the module you must execute the following command: /farewells disable.

**Example**: /farewells disable.

## Steps to set the farewells channel {#steps-to-set-the-farewells-channel}

### Step 1: Set the farewells channel {#step-1-set-the-farewells-channel}

To set the farewells channel you must execute the following command: /farewells channel `channel:<#Channel/Channel ID>`.

> Don't include `<>` when you're running the command.

**Example**: /farewells channel `channel:#farewells`.

## Steps to set the farewell message {#steps-to-set-the-farewell-message}

### Step 1: Set the farewell message {#step-1-set-the-farewell-message}

To set the farewells channel you must execute the following command: /farewells message.

> You'll have **1 minute** to perform this action.

**Example**: /farewells message.

> You can set variables in the farewell message. You can find a list of all variables by **[clicking here](farewells/variables.md)**.

> ``md
> Goodbye **{{user.tag}}**! 😧
> We look forward to your return in **{{server.name}}**. 👋
> ``
> **Message code**
>
> Goodbye **DiscordUser#0000**! 😧
> We look forward to your return in **Awesome Server**. 👋
>
> **Result message**

## Steps to set the message type {#steps-to-set-the-message-type}

### Step 1: Set the message type {#step-1-set-the-message-type}

To set the message type you must execute the following command: /farewells type `type:<Normal/Embed>`.

> Don't include `<>` when you're running the command.

**Example**: /farewells type `type:Embed`.

> If users have disabled the display of embeds, they won't see the farewell message.

## Steps to reset module settings {#steps-to-reset-module-settings}

### Step 1: Reset the module settings {#step-1-reset-the-module-settings}

To reset the module settings you must execute the following command: /farewells reset.

**Example**: /farewells reset.

> You'll be forced to confirm the action you are about to take. Once you have confirmed the action, you won't be able to recover the previous data.
