# Disable commands

This guide describes an earlier version of Filo.

## About the module {#about-the-module}

This module will allow you to disable Filo commands for all members of the server (including you).

> The documentation for this module is out of date. See an updated version by **[clicking here](../commands.md)**.

## Getting Started {#getting-started}

Before proceeding with this article, you must take into account a series of elements that can influence when you are going to carry out any action described on this page:

- Filo requires the following basic permission: `VIEW_CHANNEL`.

- You need `ADMINISTRATOR` permission to perform most of the actions in this article.

## Steps to disable a command {#steps-to-disable-a-command}

### Step 1: Disable a command {#step-1-disable-a-command}

To disable a command you must execute the following command: /commands disable `target:Command` `value:<Command>`.

> Don't include `<>` when you're running the command.

**Example**: /commands disable `taarget:Command` `value:ping`.

## Steps to enable a command {#steps-to-enable-a-command}

### Step 1: Enable a command {#step-1-enable-a-command}

To enable a command you must execute the following command: /commands enable `target:Command` `value:<Command>`.

> Don't include `<>` when you're running the command.

**Example**: /commands enable `target:Command` `value:ping`.

## Steps to disable a category of commands {#steps-to-disable-a-category-of-commands}

### Step 1: Disable a category of commands {#step-1-disable-a-category-of-commands}

To disable a category of commands you must execute the following command: /commands disable `target:Category` `value:<Category>`.

> Don't include `<>` when you're running the command.

**Example**: /commands disable `taarget:Category` `value:Core`.

## Steps to enable a category of commands {#steps-to-enable-a-category-of-commands}

### Step 1: Enable a category of commands {#step-1-enable-a-category-of-commands}

To enable a category of commands you must execute the following command: /commands enable `target:Category` `value:<Category>`.

> Don't include `<>` when you're running the command.

**Example**: /commands enable `target:Category` `value:Core`.

## Steps to reset module settings {#steps-to-reset-module-settings}

### Step 1: Reset the module settings {#step-1-reset-the-module-settings}

To reset the module settings you must execute the following command: /commands reset.

**Example**: /commands reset.
