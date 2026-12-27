---
icon: MessageCircleOff
---

# Bad words

Stop messages that contain words you don't want in your server.

## Turn it on {#enable}

```discord
/anti-bad-words enable
```

The filter starts with a short list of insults in English. Run `/anti-bad-words view` to read it. The list can include offensive terms, so run the command in a staff channel.

## Edit the list {#words}

Add or remove words of 3 to 30 characters, up to 100 in total. Uppercase and lowercase letters count as the same.

```discord-message
channel: staff
messages:
  - by: User
    command: /anti-bad-words word
    embed:
      color: main
      text: ✅ You have added the word **spoiler** as a bad word.
```

To remove a word, run the same command with `action: Remove`.

## Normal or aggressive filter {#aggressive}

| Filter | What it matches | With the word `cat` |
| --- | --- | --- |
| Normal | The whole word | Stops `cat`, allows `category` |
| Aggressive | The word anywhere, even inside another | Stops `cat` and `category` |

```discord
/anti-bad-words aggressive-filter action: Enable
```

> [!WARN]
> The aggressive filter can stop harmless words that contain one from your list. Avoid short words if you turn it on.

## Exceptions {#exceptions}

Use `/anti-bad-words channel` and `/anti-bad-words role` to exempt a channel or a role. [How exceptions and actions work](../message-filters.md#exceptions)

[Anti Bad Words in the Filo Wiki](https://wiki.filobot.xyz/en/modules/anti-bad-words)
