# Customize the documentation portal

Open a pull request against the branch you want to update, such as `docs-v2`. The repository’s webhook requests a static build when a change to the configuration, artwork, interface text or guides is merged. Each branch has its own settings and images.

| What you want to change | File to edit |
| --- | --- |
| Site name, featured guide, external menu links, artwork or palette | [site.json](../site.json) |
| Publisher name, social account, share image and card color | [social.json](../social.json) |
| Homepage title, introduction, buttons, interface text, link labels or category summaries | [en-US/ui.json](../en-US/ui.json) |
| Folder names, icons, category colors and sibling order | [en-US/folders.json](../en-US/folders.json) |
| A guide's content, title, summary or icon | Its Markdown file under [en-US](../en-US/) |
| Available languages and their display names | [locales.json](../locales.json) |

## Brand and navigation

The homepage shows up to five recently updated guides from the selected branch and language. Git supplies the update time for each original and its translation. Edit `recentArticles` in the locale’s `ui.json` to change the section title and `noRecentArticles` for the text shown when dates are unavailable. The language picker displays each locale’s `name` from `locales.json`, such as `Español` for `es-ES`. [English interface settings](../en-US/ui.json) · [Published languages](../locales.json)

- `name` sets the portal name. `startPage` is the full path of the homepage's featured guide, such as `essentials/getting-started`, without a locale or `.md` extension.
- `assets.logo`, `assets.hero` and `assets.favicon` reference PNG files under [assets](../assets/). Replace an image there or change its path. The browser uses the favicon for its tab.
- `theme` accepts three- or six-digit hexadecimal colors. `ink` and `text` control primary text, `muted` and `faint` secondary text, `blue` the accent, `line` borders, `rail` the navigation background, `pale` highlighted backgrounds and `white` light surfaces.
- `links` is an ordered list. Each entry has a stable `id`, a default English `label`, an HTTPS `href` and a Lucide `icon`. Use the same ID under `links` in the locale's `ui.json` for an editable or translated label. An empty list hides these links.
- The install notice uses `installApp` and `installSafari`. Customize the version footer with `platformVersion` and the update dialog with `updateTitle`, `updateMessage`, `updateNow`, `updateLater` and `updateFailed`. Edit the English strings in `en-US/ui.json` and translate them through Weblate.
- **Edit on GitHub** opens the English source Markdown on the selected branch, in every interface language. Translations are maintained in Weblate. Set `editOnGitHub` in a locale’s `ui.json` to customize the button text. An empty `githubUrl` in `site.json` hides the shortcut for that branch.

## Social previews

Edit `social.json` in the root of the branch to customize its shared links. Each setting is optional. Branches without this file use Filo’s publisher identity.

| Setting | What to enter |
| --- | --- |
| `siteName` | Publisher name, such as `Filobot`. |
| `account` | The publisher’s X handle, including the leading `@`. |
| `image` | An absolute HTTPS URL for a publicly accessible image. A square image works well in the compact preview. |
| `imageAlt` | A short, single-line description of the image for people who cannot see it. Update this when replacing the artwork. |
| `color` | A six-digit hex color for platforms that display an accent, such as `#67B5E6`. |

The guide’s title and opening summary supply the text for its preview. Edit the English guide to change those words and use Weblate for its translations.

## Add a subcategory

Create a guide under the new directory, then add a key for the **full folder path** in `en-US/folders.json`. This example groups abuse reports under moderation.

```json
{
  "moderation": { "label": "Moderation", "icon": "shield-check" },
  "moderation/reports": {
    "label": "Reports",
    "icon": "flag",
    "order": 1,
    "tone": "#80559e",
    "tint": "#f2eaf8",
    "line": "#ddcde9"
  }
}
```

The icon, priority and colors come from the English file in every language. Lower priorities appear first among siblings. The top-level URL segment `branches` is reserved for older bookmarks. A label can also be a plain string. To describe a homepage category, add its path and description under `summaries` in `en-US/ui.json`. [Choose a Lucide icon](https://lucide.dev/icons/)

## Publish a translation

Weblate writes translated interface strings, visible folder labels and guides into the matching locale directory. Keep source keys, paths, icon identifiers and section IDs stable. A shared link such as `/moderation/reports/` opens in the recipient’s selected branch and language. Tell the reader which branch to choose when the guide belongs only to that edition. Older bookmarks with a valid branch ID select that branch and switch to the clean article address. [Contribution guide](../en-US/reference/contributing.md) · [Weblate setup](../weblate/README.md)
