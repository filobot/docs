---
icon: BookOpen
---

# Contribute to the documentation

Correct a bot command, explain a permission, or write a new guide. Start with the US English Markdown in `filobot/docs` on the branch you want to update. The examples here use `docs-v2`.

## Choose a file {#choose}

For a correction, edit the existing guide under `en-US/` so readers can keep using their bookmarks. For a new guide, choose the task it will help someone complete. Use English folder names and a lowercase filename with hyphens, such as `en-US/moderation/modules/reports/check-access.md`. The folders form part of the address, so different folders can each contain a `setup.md`. [Browse the English guides](https://github.com/filobot/docs/tree/docs-v2/en-US)

## Write the guide {#write}

Give the guide one level-one heading and put a short summary in the next paragraph. An optional YAML header at the very top sets the article icon. Here is a complete example.

```markdown
---
icon: shield-check
---

# Check access to the report channel

Check whether Filo can see the channel where reports should appear.

## Review channel permissions {#check-channel}

Open the channel's permission settings and check whether Filo can view it.
```

Choose a Lucide icon by its name, for example `shield-check` or `ShieldCheck`. Set it on the English file at the article's full path. The Spanish version inherits it. The reader uses `FileText` if you omit the icon or the installed Lucide version does not contain it. [Browse Lucide icons](https://lucide.dev/icons/)

Use paragraphs, simple lists, quotes, fenced code blocks and Markdown tables. Give sections distinct IDs such as `{#check-channel}` and keep those IDs when translating. Link to other guides with relative paths and, when needed, a section ID. From this page, `../essentials/getting-started.md#invite` opens the invitation steps. [Invite Filo](../essentials/getting-started.md#invite)

## Links and callouts {#links-and-callouts}

Write an external link as `[Filo website](https://filo.gg/)`. The reader displays the label as a clickable link. Use a relative destination such as `[Invite Filo](../essentials/getting-started.md#invite)` to open another guide in the reader’s current branch and language.

A line starting with `>` creates an informational note. To choose another type, put `[!WARN]`, `[!DANGER]`, `[!SUCCESS]`, `[!TIP]` or `[!IMPORTANT]` on the first quoted line. Keep the marker in English when translating. Prefix each following line of the note with `>`.

```markdown
> [!WARN]
> Check the English guide and its translations before removing a section.
> Update any links pointing to that section in the same pull request.
```

> [!TIP]
> Open the [Filo website](https://filo.gg/) from the preview to check an external link.

## Show a Discord message {#discord-messages}

Write a `discord-message` block to show what a member sees in Discord. The reader draws it with Filo's avatar and colors. Call the person who uses Filo `User`: the reader translates that name into each language. Everyone gets one of Discord's default avatars. A single message needs only its own properties:

````markdown
```discord-message
by: User
command: /anti-spam enable
embed:
  color: main
  text: ✅ The **anti spam** module has been successfully enabled.
```
````

For a conversation, name the channel and list its messages:

````markdown
```discord-message
channel: general
messages:
  - author: Zed
    text: Hi <@User>! Where can I read the rules?
  - author: User
    text: They are in <#rules>.
```
````

This is how the second example looks:

```discord-message
channel: general
messages:
  - author: Zed
    text: Hi <@User>! Where can I read the rules?
  - author: User
    text: They are in <#rules>.
```

| Property | What it adds |
| --- | --- |
| `author` | The name of a person. Leave it out when Filo speaks. |
| `by` and `command` | Who used a command, above Filo's answer. Write both. |
| `text` | The message. Start with `text: \|` to write several lines. |
| `embed` | A card with `title`, `text`, `fields`, `footer`, and `color`. In a report or a log, write `server` and `date` instead of `footer` to add the server's icon. |
| `buttons` | A list of `label` and `style`: `primary`, `secondary`, `success`, `danger`, or `link`. |
| `menu` | The text of a closed selection menu. |

- Each entry in `fields` has a `name` and a `value`. Add `inline: true` to place several side by side.
- The colors are `main`, `info`, `warning`, `error`, `yellow`, `green`, `warn`, `kick`, `ban`, `mute`, and `timeout`.
- Mention people, roles, and channels by name with `<@User>`, `<@&Moderators>`, and `<#general>`. When Filo links a name, write `[Zed](#)` or `[#general](#)`.
- Put quotes around a value that starts with a symbol or contains `: ` or ` #`, such as `value: "#12"`.

> [!IMPORTANT]
> Copy the text that Filo really sends. Use invented names, and never a real person's name, ID, or message.

When translating, keep the property names, colors, and styles in English.

## Customize folders and navigation {#folders}

When adding a folder, edit `en-US/folders.json`. Use the full directory path as its key, without a leading or trailing slash. For example, `"moderation/modules": { "label": "Modules", "icon": "layers", "order": 10 }` labels and styles a nested folder. Use `tone`, `tint` and `line` for hex accent, background and border colors. A nonnegative `order` sorts lower numbers first among siblings. A string such as `"Modules"` remains valid for a label alone. [English folder settings](https://github.com/filobot/docs/blob/docs-v2/en-US/folders.json)

Weblate translates the label at the same path. Keep the English key when Weblate writes the translated label. All languages use the English icon, colors and order. The folder’s URL keeps its English path even when its label changes. [Folder translation settings](https://github.com/filobot/docs/blob/docs-v2/weblate/README.md#folder-labels-and-icons)

Share the article path, for example `/reference/contributing/`. It opens in the recipient’s selected branch and language. For a guide published only on `docs-v2`, ask the recipient to select that branch before opening the link. The website remembers these choices in separate cookies. Older bookmarks containing a valid branch ID select that branch and reopen at the clean article URL.

The original wiki guides in this branch are ordinary articles inside `en-US/legacy/`. The matching Spanish and Traditional Chinese versions use `es-ES/legacy/` and `zh-TW/legacy/`. Choose this branch and open the Legacy category to browse them. [Archived reports guide](../legacy/modules/reports.md)

To retire a guide, remove its English Markdown file and all available translations in the same pull request. Update any links that point to it, including links in translated guides. The portal removes the page from navigation and search when the change is published.

You can also propose changes to the site’s branding, link destinations, starting guide and main palette in `site.json`. For homepage and interface wording, edit `en-US/ui.json`. Keep full category paths as keys in `summaries` and site link IDs as keys in `links`. Weblate manages the translated wording in each locale’s `ui.json`. These files are in the public content repository, so you can propose edits from your browser. [Portal customization reference](https://github.com/filobot/docs/blob/docs-v2/docs/portal-settings.md) · [Site configuration](https://github.com/filobot/docs/blob/docs-v2/site.json) · [English interface](https://github.com/filobot/docs/blob/docs-v2/en-US/ui.json)

## Preview your change {#preview}

To edit the guide you are reading, select **Edit on GitHub** in the article header. The editor opens the English original on the branch you are reading, even when you are viewing a translation. Use Weblate to update a translation. You can also sign in to GitHub, open `en-US/` on your target branch and select the pencil on a guide or **Add file → Create new file** in the appropriate folder. Select **Preview** to check your headings, links and code blocks. Use **Commit changes** to save to a new branch. If you have no write access, GitHub offers a fork so you can propose the edit in a pull request. [Open the English guides on GitHub](https://github.com/filobot/docs/tree/docs-v2/en-US)

GitHub runs **Check documentation** on the pull request. Open the **Checks** tab to see the result and the file that needs attention.

## Submit and translate {#submit}

1. If you edited locally, push your branch to your fork or to `filobot/docs`. On GitHub, choose your target branch (here `docs-v2`) as **base** and your branch as **compare**, then select **Create pull request**. Explain which task the change helps with and how you checked any commands or permissions. [Compare your branch with docs-v2](https://github.com/filobot/docs/compare/docs-v2...docs-v2)
2. The English guide can publish as soon as the change is merged. At the same article URL, a reader using Spanish sees English until the first translation arrives. An existing guide keeps its last Spanish text in the meantime.
3. Use Weblate for Spanish revisions once the project component is connected. Its pull request returns the translated Markdown under `es-ES/` at the same relative path. Review the wording, code examples and section IDs before merging. [Weblate workflow for Filo](https://github.com/filobot/docs/blob/docs-v2/weblate/README.md)
