# Filo documentation

[Read the documentation at docs.filo.gg](https://docs.filo.gg/)

This repository contains the guides, navigation and translations published at docs.filo.gg. Write original documents and interface text in US English (`en-US`). Weblate manages translations in matching locale directories, including Spanish for Spain (`es-ES`). An article has one public URL across branches and languages. When you share it, the recipient sees their selected branch and language. The site remembers both choices for your next visit. [Supported locales](locales.json)

The selector lists the actual branches in `filobot/docs`, including branches that currently have no guides. A first visit opens GitHub’s default branch. The reader restores a different saved branch if it still exists. Selecting the default or confirming that a saved branch has disappeared clears its cookie. Older links containing a valid branch ID select that branch and reopen at the clean article URL. When GitHub is unavailable, the reader uses its available catalog. A new branch can appear before its documentation finishes building. [Branches in GitHub](https://github.com/filobot/docs/branches)

The `main` branch currently serves the original wiki. In `docs-v2`, the same 32 archived guides are an ordinary category under `en-US/legacy/`, with translations in `es-ES/legacy/` and `zh-TW/legacy/`. To follow a link to a guide specific to this edition, select `docs-v2` in the reader, then open the link. For example, the archived reports guide uses `/legacy/modules/reports/`. [Archived reports guide](https://docs.filo.gg/legacy/modules/reports/) · [English files](en-US/legacy/) · [Spanish files](es-ES/legacy/) · [Traditional Chinese files](zh-TW/legacy/) · [Historical main branch](https://github.com/filobot/docs/tree/main)

## Contribute a guide

You can edit Markdown, navigation and settings in GitHub and propose a change through a fork and pull request. Open a guide and select **Edit on GitHub** to edit its English original on the branch you are reading. Weblate manages the translations. Select `docs-v2` to read the contribution guide in the portal. [Read the contribution guide](https://docs.filo.gg/reference/contributing/) · [English source](en-US/reference/contributing.md) · [Spanish translation file](es-ES/reference/contributing.md)

1. Find or create the English guide under `en-US/` on the branch that should receive it. The examples here use `docs-v2`. Use English directory names and a lowercase filename with hyphens, such as `first-steps.md`. The full relative path identifies the article, so `moderation/modules/anti-spam/setup.md` and `moderation/modules/anti-raid/setup.md` are distinct. Weblate writes the Spanish version at the same relative path under `es-ES/`.
2. Start the article with a level-one heading and a summary paragraph. Add a stable section ID such as `## Open the setup menu {#setup}` and preserve it in translations. The reader supports headings, paragraphs, simple lists, blockquotes, fenced code and Markdown tables. [Example guide](en-US/essentials/getting-started.md)
3. Check commands and permissions against the current bot implementation when adapting historical instructions. Update the source notes if a procedure or reference changes. [Sources and editorial decisions](docs/wiki-sources.md)
4. Open a pull request against the branch you are updating. An English update can publish while Weblate prepares the translated Markdown. A new guide remains readable in English until its translation arrives. An existing guide keeps its last Spanish text in the meantime. [Weblate setup](weblate/README.md)

To set an article’s icon, put a YAML header before the English title. Translations inherit the icon from that file. Both `book-open` and `BookOpen` identify the same Lucide icon. A missing or unrecognized article icon uses `FileText`. [Browse Lucide icons](https://lucide.dev/icons/)

```yaml
---
icon: book-open
---
```

## Customize folders

In `en-US/folders.json`, use the actual directory path relative to the language root as the key. Keep all parent directories and omit leading and trailing slashes. The key stays the same in every language and forms part of the public URL. A simple string supplies a label. To add an icon, turn the value into an object and move the same text into `label`. [English folder settings](en-US/folders.json)

For example, a `moderation/modules` directory can define a label, a Lucide icon, colors and its position among sibling directories. `tone` sets the accent color, `tint` the background and `line` the border. Use hex colors. `order` accepts a nonnegative integer, with lower numbers first.

```json
{
  "moderation": { "label": "Moderation", "icon": "shield-check" },
  "moderation/modules": {
    "label": "Modules",
    "icon": "layers",
    "tone": "#80559e",
    "tint": "#f2eaf8",
    "line": "#ddcde9",
    "order": 10
  }
}
```

Weblate translates the `label` at the same path. The Spanish file uses that same directory key with its translated label. The English source supplies the icon, colors and order for all languages. A missing or empty translated label falls back to English, then to the built-in label for a known top-level category or the directory name. Existing string-only folder maps remain readable. [Spanish folder labels](es-ES/folders.json) · [Folder component in Weblate](weblate/README.md#folder-labels-and-icons)

## Customize the site and interface

Edit `site.json` for site branding, links, the starting guide and the main color palette. Edit `en-US/ui.json` for English homepage and interface text. In that file, `summaries` uses each category’s full directory path and `links` uses the link ID defined in `site.json`. Keep those keys stable. Weblate writes the translated interface text to `es-ES/ui.json` and the corresponding directories for other languages. You can propose all of these changes through a pull request here. [Portal customization reference](docs/portal-settings.md) · [Site settings](site.json) · [English interface](en-US/ui.json) · [Interface component in Weblate](weblate/README.md#interface-text)

To change the publisher name, account, artwork or accent used when sharing a link, edit the branch’s social settings. [Social preview settings](docs/portal-settings.md#social-previews) · [Current values](social.json)

## Preview an edit

Use the **Preview** tab in GitHub’s Markdown editor to check the text, code blocks and headings.

Open the **Checks** tab on your pull request to see the results of **Check documentation**. It checks article titles and summaries, local links, section IDs, Discord message examples, folder settings and referenced images. If a check fails, open its log to find the file and line to edit.

## Publish content changes

The `filobot/docs` repository webhook sends push, branch creation, branch deletion and repository events to the Cloudflare Pages deploy hook. This covers all real branches, including the historical `main` branch, independently of their workflow files. A push or merge from Weblate also requests a fresh deployment. The site rebuilds from the current documentation branches. [GitHub webhook events](https://docs.github.com/en/webhooks/webhook-events-and-payloads)

1. To replace the deploy hook, open the documentation site’s Pages project in **Cloudflare → Workers & Pages**. Under **Settings → Build → Add deploy hook**, choose `production` as **Branch to build**. It must match the project’s production branch, because Pages publishes a build of any other branch as a preview. Update the existing GitHub repository webhook’s payload URL to the generated URL. Save the same URL as `PAGES_DEPLOY_HOOK_URL` in the `production` environment of `filobot/docs-frontend`, which uses it for reader releases. Keep the URL private. [Cloudflare Pages deploy hooks](https://developers.cloudflare.com/pages/configuration/deploy-hooks/)
2. In **filobot/docs → Settings → Secrets and variables → Actions → Repository secrets**, create or update the secret for manual rebuilds. Set **Name** to `PAGES_DEPLOY_HOOK_URL`, paste the complete URL under **Secret** and save. Anyone with this URL can request a build. [Repository secrets](https://github.com/filobot/docs/settings/secrets/actions)
3. To verify a publication, open the latest delivery in the repository’s **Settings → Webhooks**, then confirm the resulting `production` deployment succeeded in **Cloudflare Pages → Deployments**. A successful webhook response confirms the build request. The deployment log and updated article confirm publication. [Repository webhooks](https://github.com/filobot/docs/settings/hooks)

**Rebuild documentation** is a manual recovery action that uses `PAGES_DEPLOY_HOOK_URL`. GitHub enables **Run workflow** when the workflow file is present on the repository’s default branch. While historical `main` lacks that file, use **Redeliver** on a recent repository webhook delivery or retry the deployment in Pages. [Manual workflow](.github/workflows/rebuild-documentation.yml) · [Running a workflow manually](https://docs.github.com/en/actions/managing-workflow-runs-and-deployments/managing-workflow-runs/manually-running-a-workflow)
