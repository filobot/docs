# Member Counter

This guide describes an earlier version of Filo.

## About the module {#about-the-module}

This module will allow you to display the member count of your guild in a voice channel.

## Getting Started {#getting-started}

Before proceeding with this article, you must take into account a series of elements that can influence when you are going to carry out any action described on this page:

- Filo requires the following advanced permissions: `VIEW_CHANNEL` and `MANAGE_CHANNELS`.

- Filo requires the following basic permission: `VIEW_CHANNEL`.

- You need `ADMINISTRATOR` permission to perform most of the actions in this article.

## Steps to enable the module {#steps-to-enable-the-module}

### Step 1: Enable the module {#step-1-enable-the-module}

To enable the module you must execute the following command: /member-counter enable `module:Member counter channel`.

**Example**: /member-counter enable `module:Member counter channel`.

## Steps to disable the module {#steps-to-disable-the-module}

### Step 1: Disable the module {#step-1-disable-the-module}

To disable the module you must execute the following command: /member-counter disable `module:Member counter channel`.

**Example**: /member-counter disable `module:Member counter channel`.

## Steps to set the member-counter channel {#steps-to-set-the-member-counter-channel}

### Step 1: Set the member-counter channel {#step-1-set-the-member-counter-channel}

To set the member-counter channel you must execute the following command: /member-counter channel `channel:<Channel/Channel ID>`.

> Don't include `<>` when you're running the command.

**Example**: /member-counter channel `channel:123456789123456789`.

> The channel you select must be **voice channel**, otherwise the module won't work.

> Filo requires the following advanced permissions: `VIEW_CHANNEL` and `MANAGE_CHANNELS`.

## Steps to set the member-counter channel name {#steps-to-set-the-member-counter-channel-name}

### Step 1: Set the member-counter channel name {#step-1-set-the-member-counter-channel-name}

To set the member-counter channel name you must execute the following command: /member-counter name `name:<Name {{members}}>`.

> Don't include `<>` when you're running the command.

> The channel name can't exceed **100 characters** in length and must include the variable `{{members}}` in the content.

**Example**: /member-counter name `name:👥 Members: {{members}}`.

## Steps to reset module settings {#steps-to-reset-module-settings}

### Step 1: Reset the module settings {#step-1-reset-the-module-settings}

To reset the module settings you must execute the following command: /member-counter reset.

**Example**: /member-counter reset.

> You'll be forced to confirm the action you are about to take. Once you have confirmed the action, you won't be able to recover the previous data.
