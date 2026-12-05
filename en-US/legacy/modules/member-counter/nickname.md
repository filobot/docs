# Member Counter Nickname

This guide describes an earlier version of Filo.

## About the module {#about-the-module}

This module will allow you to set a member counter on Filo's nickname.

## Getting Started {#getting-started}

Before proceeding with this article, you must take into account a series of elements that can influence when you are going to carry out any action described on this page:

- Filo requires the following advanced permission: `CHANGE_NICKNAME`.

- Filo requires the following basic permission: `VIEW_CHANNEL`.

- You need `ADMINISTRATOR` permission to perform most of the actions in this article.

## Module exceptions {#module-exceptions}

This module has exceptions, which means that it won't work if some of the requirements mentioned below are met:

- If Filo doesn't have `CHANGE_NICKNAME` permission. **^1^**

**^1^** If this requirement is met, the module settings will be reset.

## Steps to enable the module {#steps-to-enable-the-module}

### Step 1: Enable the module {#step-1-enable-the-module}

To enable the module you must execute the following command: /member-counter enable `module:Member counter nickname`.

**Example**: /member-counter enable `module:Member counter nickname`.

## Steps to disable the module {#steps-to-disable-the-module}

### Step 1: Disable the module {#step-1-disable-the-module}

To disable the module you must execute the following command: /member-counter disable `module:Member counter nickname`.

**Example**: /member-counter disable `module:Member counter nickname`.

## Steps to set the nickname {#steps-to-set-the-nickname}

### Step 1: Set the nickname {#step-1-set-the-nickname}

To set the nickname you must execute the following command: /member-counter nickname `nickname:<Name {{members}}>`.

> Don't include `<>` when you're running the command.

> The nickname can't exceed **32 characters** in length and must include the variable `{{members}}` in the content.

**Example**: /member-counter nickname `nickname:👥 Members: {{members}}`.

## Steps to reset module settings {#steps-to-reset-module-settings}

### Step 1: Reset the module settings {#step-1-reset-the-module-settings}

To reset the module settings you must execute the following command: /member-counter reset.

**Example**: /member-counter reset.

> You'll be forced to confirm the action you are about to take. Once you have confirmed the action, you won't be able to recover the previous data.
