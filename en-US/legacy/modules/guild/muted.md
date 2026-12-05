# Muted Role

This guide describes an earlier version of Filo.

## About the module {#about-the-module}

This module will allow you to set the Muted role.

## Getting Started {#getting-started}

Before proceeding with this article, you must take into account a series of elements that can influence when you are going to carry out any action described on this page:

- Filo requires the following basic permission: `VIEW_CHANNEL`.

- You need `ADMINISTRATOR` permission to perform most of the actions in this article.

## Steps to create the muted role {#steps-to-create-the-muted-role}

### Step 1: Create the the muted role {#step-1-create-the-the-muted-role}

To create the the muted role you must execute the following command: /core roles muted.

**Example**: /core roles muted.

> Filo requires the following advanced permissions: `VIEW_CHANNEL`, `MANAGE_CHANNELS` and `MANAGE_ROLES`.

## Steps to set a existing muted role {#steps-to-set-a-existing-muted-role}

### Step 1: Set a existing muted role {#step-1-set-a-existing-muted-role}

To set a existing muted role you must execute the following command: /core roles muted `role:<@Role/Role ID>`.

> Don't include `<>` when you're running the command.

**Example**: /core roles muted `role:@Muted`.

## Steps to reset module settings {#steps-to-reset-module-settings}

### Step 1: Reset the module settings {#step-1-reset-the-module-settings}

To reset the module settings you must execute the following command: /core roles reset.

**Example**: /core roles reset.

> You'll be forced to confirm the action you are about to take. Once you have confirmed the action, you won't be able to recover the previous data.
