---
icon: ShieldCheck
---

# Auto moderation

Set up moderation levels that apply a sanction when a member meets the conditions you choose.

## Start with the default levels {#default-levels}

Filo includes four levels based on active warnings. Review them before you enable the module.

| Active warnings | Sanction |
| --- | --- |
| 3 | Kick |
| 6 | Temporary mute for 1 hour |
| 9 | Mute |
| 12 | Temporary ban for 14 days |

Warnings from your team and from [message filters](message-filters.md) both count.

> [!IMPORTANT]
> When a level acts, the warnings it counted stop counting. With the default levels, a member is kicked at the third warning and starts again from zero, so the later levels rarely apply. [Build levels that escalate](#escalate)

```discord-message
channel: general
messages:
  - embed:
      color: warn
      text: ✅ **[Zed](#)** (123456789012345678) has been warned from the guild.
      fields:
        - name: Case ID
          value: "#18"
        - name: Reason
          value: The message you have sent is very similar to the previous ones.
  - embed:
      color: kick
      text: ✅ **[Zed](#)** (123456789012345678) has been kicked from the guild.
      fields:
        - name: Case ID
          value: "#19"
        - name: Reason
          value: "Meet the requirements of the Auto Moderation level #1."
```

## Open the module {#open}

Run `/setup`. Choose **Moderation modules**, then **Auto Moderation**. Open the configuration to review the existing levels.

## Configure a level {#level}

Create a level and add a condition. For a rule based on repeated warnings, select a member's sanction count by type, choose warnings, and enter the comparison and threshold. The menu also offers conditions based on the member's roles. Select the sanction for the level and its duration if required.

You can have up to 5 levels with up to 3 conditions each. Mark a condition as required if the level must never apply without it.

| Condition | Example of use |
| --- | --- |
| Number of sanctions | Three warnings in the last week |
| Role | Members who do not have the **Verified** role |
| Name, username, or nickname | Accounts that imitate your staff |
| Membership screening | Members who have not accepted the rules |
| Profile badges | Accounts that Discord marks as spammers |

The sanctions are Warn, Kick, Mute, Temporary mute, Timeout, Ban, Temporary ban, and Softban. A temporary sanction lasts from 1 minute to 31 days, and a timeout up to 28 days. Both mutes appear after you [set up the muted role](muted-role.md).

> [!TIP]
> Use names only together with another condition. Filo also matches similar names, so a level based on a name alone can reach an innocent member.

## Build levels that escalate {#escalate}

Let each level count the sanctions of the previous one. The earlier sanction still counts even after the warnings behind it stop counting.

| Level | Condition | Sanction |
| --- | --- | --- |
| 1 | 3 warnings | Temporary mute for 1 hour |
| 2 | 2 temporary mutes | Kick |
| 3 | 2 kicks | Temporary ban for 14 days |

## When does Filo check the levels? {#checks}

Filo checks a member when they join, send or edit a message, or receive a warning. It checks each person at most once every 60 seconds, so a sanction can arrive with their next message instead of right away.

> [!TIP]
> Compare with "greater than or equal to" instead of "equal to". If a member receives several warnings in a minute, the count can jump past the exact number.

## Review the rule {#review}

Open the module settings to review the conditions and sanction together. Check which roles should be exempt, then enable the module when you are ready. You can exempt up to 25 roles.

[Auto moderation in the Filo Wiki](https://wiki.filobot.xyz/en/modules/auto-moderation)
