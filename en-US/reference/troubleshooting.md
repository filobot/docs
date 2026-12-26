---
icon: LifeBuoy
---

# Troubleshooting

Find out what an error from Filo means and how to fix it.

## Something went wrong {#something-went-wrong}

This general message can have two causes.

```discord-message
channel: staff
messages:
  - by: User
    command: /ban
    embed:
      color: error
      title: 🚨 Something went wrong while trying to execute that action
      text: "**[Contact us](#)** for further instructions on what happened."
    buttons:
      - label: Contact us
        style: link
```

- **Filo lacks something.** Most often it is a permission or a role in the wrong place. [Check roles and permissions](../essentials/permissions.md), then try again.
- **Filo or Discord has a problem.** If the permissions are right, select **Contact us** and tell the support team which command you used and when. If the message includes an ID, copy it too.

## A module is disabled {#module-disabled}

The command needs a module that is off. The message names the module and the command that enables it.

```discord-message
channel: staff
messages:
  - by: User
    command: /welcomes channel
    embed:
      color: error
      text: |
        🛑 The **welcomes** module needs to be enabled before.

        **TIP**: Enable this module by executing this command: **/welcomes enable** `module: Welcome message`.
```

## A module is on but does nothing {#module-does-nothing}

Check these points in order:

1. Run the module's `view` command and confirm its status and channel. Filo can turn a module off when its channel or webhook disappears.
2. [Check Filo's permissions in the channel](../essentials/permissions.md#channel-access).
3. [Check the role order](../essentials/permissions.md#role-order). Filo cannot act on a member whose highest role is level with its own or above it.
4. Test with an account that has no staff role. [Filters ignore administrators and exempt roles](../moderation/message-filters.md#exceptions).

## You cannot run a command {#missing-permission}

The message names the permission you need. Ask an administrator to give it to one of your roles, either in Discord or as a [Filo permission](filo-permissions.md).

If the message says that administrators disabled the command, someone turned it off in `/setup`. [Manage command access](commands.md#access)

## You cannot act on a member {#member-out-of-reach}

Your highest role must be above the member's highest role. Some members are always out of reach, such as the server owner, administrators, and people with **EVADE_SANCTIONS**. [Who can sanction whom](../moderation/sanctions.md#who)

## The setup menu stopped working {#setup-expired}

The menu lasts 14 minutes, and opening a new one closes the previous one. Run `/setup` again.

## An API does not respond {#api-error}

Some commands, such as game statistics and the weather, get their data from another service. Wait a few minutes and try again.

## Filo does not answer at all {#no-answer}

1. Check [Filo's status](https://status.filo.gg).
2. Type `/` in the channel. If Filo's commands do not appear, check that you have **Use Application Commands** there.
3. Open **Server Settings → Integrations → Filo** and check that no one restricted the command or the channel.
4. If the commands do not appear in any channel, [invite Filo again](https://filo.gg/invite). You don't need to remove it first.

## You still need help {#support}

Join [Filo's Discord server](https://filo.gg/discord) and describe what you did, what you expected, and what happened. Include a screenshot of the error if you have one.

[Common errors in the Filo Wiki](https://wiki.filobot.xyz/en/topics/errors)
