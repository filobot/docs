---
icon: Repeat
---

# Repeated text

Stop messages that fill the chat with the same words over and over.

## Turn it on {#enable}

```discord
/anti-repeated-text enable
```

Filo looks at messages with more than 7 words and acts when repetition makes up more than 85% of the text. You don't need to set a limit.

```discord-message
channel: general
messages:
  - author: Zed
    text: buy now buy now buy now buy now buy now buy now buy now buy now
  - embed:
      color: warn
      text: ✅ **[Zed](#)** (123456789012345678) has been warned from the guild.
      fields:
        - name: Case ID
          value: "#14"
        - name: Reason
          value: The message you have sent contains repeated text.
```

This filter reads one message at a time. For the same message sent several times, use the [spam filter](spam.md).

## Exceptions {#exceptions}

Use `/anti-repeated-text channel` and `/anti-repeated-text role` to exempt a channel or a role, such as a channel for games where people repeat words. [How exceptions and actions work](../message-filters.md#exceptions)

[Anti Repeated Text in the Filo Wiki](https://wiki.filobot.xyz/en/modules/anti-repeated-text)
