---
icon: Flag
---

# Member and message reports

Let members flag a message or another member for your moderation team to review.

## Choose what members can report {#types}

In `/setup`, open **Community modules → Reports**. Member reports and message reports have separate settings. Select the type you want to configure.

## Set a destination {#destination}

Choose a private channel your moderators can read. In that channel Filo needs **View Channel**, **Send Messages**, **Embed Links**, and **Read Message History**. Give each report type its own destination, separate from audit logs.

Enable the selected report type. In its configuration you can also select which roles to notify and how much evidence a report must include.

## Adjust the rules {#rules}

| Setting | What it changes |
| --- | --- |
| Notified roles | Up to 5 roles that Filo mentions with each report |
| Ignored role | A role whose members cannot send reports |
| Evidence | How many links a report must include, from 0 to 5 |
| Reason length | The shortest and longest reason for members and reviewers |
| Direct messages | Whether the person who reported learns the result |
| Reviewed reports | Whether Filo deletes a report after someone reviews it |
| Exceptions | Up to 25 channels without reports or roles that cannot be reported |

> [!TIP]
> Ask for at least one link if you receive many reports without proof. Filo accepts links to Imgur, Gyazo, YouTube, and files uploaded to Discord.

## Submit a report {#submit}

Open the context menu on a member or message in Discord. Under **Apps**, select Filo's report action and follow the prompts. Check that the report reached the channel configured for that type.

You can also report a member with a command:

```discord
/report member member: @Zed reason: Sends scams by direct message
```

Members must wait 60 seconds between two reports. They cannot report themselves, bots, the server owner, or members with **Administrator** or **Manage Server**.

## Review a report {#review}

Each report arrives with its details and the buttons to act on it.

```discord-message
channel: reports
messages:
  - text: <@&Moderators>
    embed:
      color: yellow
      title: Report log
      fields:
        - name: Event triggered
          value: Reported Member.
        - name: Status
          value: Pending.
        - name: Member
          value: "**[Zed](#)** (123456789012345678)"
        - name: Case ID
          value: "#4"
          inline: true
        - name: Date
          value: 12/26/2026 @ 10:24 AM (a few seconds ago)
          inline: true
        - name: Responsible
          value: "**[User](#)** (234567890123456789)"
        - name: Reason
          value: Sends scams by direct message
      server: Night Owls
      date: Today at 10:24 AM
    buttons:
      - label: Approve
        style: success
      - label: Deny
        style: danger
      - label: Ignore
      - label: Miscellaneous actions
        style: primary
```

| Button | What it does |
| --- | --- |
| Approve | Accepts the report and asks you for a reason. |
| Deny | Rejects the report and asks you for a reason. |
| Ignore | Gives the ignored role to the person who reported, so they cannot send more reports. Select it again to remove the role. The report stays open. |
| Miscellaneous actions | Opens the member's avatar or profile. |
| Manage this message | Opens the actions for the message. It appears in message reports. |

To use **Ignore**, first [choose an ignored role](#rules) for member reports. Approving a report does not sanction anyone. Decide what to do next with a [sanction command](sanctions.md).

To review reports, a moderator needs **Manage Roles** in Discord or one of Filo's permissions: **APPROVE_REPORTS**, **DENY_REPORTS**, or **MANAGE_REPORTS**. [Assign Filo permissions](../reference/filo-permissions.md)

[Reports in the Filo Wiki](https://wiki.filobot.xyz/en/modules/reports)
