# Filo documentation

[Read the documentation at docs.filo.gg](https://docs.filo.gg/)

This public repository supplies the guides and navigation for Filo’s web, Android and iOS readers. Write original documents and interface text in US English (`en-US`). Weblate manages translations in matching locale directories, including Spanish for Spain (`es-ES`). The language directories organize files in Git. All languages share one public URL for each article, such as `/moderation/reports/`. The web reader uses a language cookie, and the mobile apps use the reader’s saved preference. With JavaScript disabled, the static site serves English HTML. [Supported locales](locales.json)

The original Wiki.js guides are preserved under `legacy/`. English files sit directly inside that directory, Spanish files are under `legacy/es-ES/`, and Traditional Chinese files are under `legacy/zh-TW/`. The archive opens at `/legacy/` and an archived guide has an address such as `/legacy/modules/reports/`. Other Git editions use `/branches/<id>/…`. Their public article URLs also omit the locale. [Read the archive](https://docs.filo.gg/legacy/) · [Archive source](legacy/) · [Historical main branch](https://github.com/filobot/docs/tree/main)

## Contribute a guide

You can edit Markdown, navigation and settings in GitHub and propose a change through a fork and pull request. Read access to the private frontend is only needed for a local preview of the full reader. [Read the contribution guide](https://docs.filo.gg/reference/contributing/) · [English source](en-US/reference/contributing.md) · [Spanish translation file](es-ES/reference/contributing.md)

1. Find or create the English guide under `en-US/` on `docs-v2`. Use English directory names and a lowercase filename with hyphens, such as `first-steps.md`. The full relative path identifies the article, so `moderation/modules/anti-spam/setup.md` and `moderation/modules/anti-raid/setup.md` are distinct. Weblate writes the Spanish version at the same relative path under `es-ES/`.
2. Start the article with a level-one heading and a summary paragraph. Add a stable section ID such as `## Open the setup menu {#setup}` and preserve it in translations. The reader supports headings, paragraphs, simple lists, blockquotes, fenced code and Markdown tables. [Example guide](en-US/essentials/getting-started.md)
3. Check commands and permissions against the current bot implementation when adapting historical instructions. Update the source notes if a procedure or reference changes. [Sources and editorial decisions](docs/wiki-sources.md)
4. Open a pull request against `docs-v2`. An English update can publish while Weblate prepares the translated Markdown. A new guide remains readable in English until its translation arrives. An existing guide keeps its last Spanish text in the meantime. [Weblate setup](weblate/README.md)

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

## Preview an edit

Use the **Preview** tab in GitHub’s Markdown editor to check the text, code blocks and headings. For a full local preview with access to `filobot/docs-frontend`, place the `docs` and `docs-frontend` checkouts side by side. Start a content branch from `docs-v2`. In `docs-frontend`, use the Node.js version in `.nvmrc`, run `npm ci` followed by `npm run dev`, and open the address shown by Vite. Select your content branch in the version menu. [Frontend setup](https://github.com/filobot/docs-frontend#run-locally)

Pull requests targeting `main` or `docs-v*` can run **Check documentation**. It checks locale declarations, modern article titles and summaries, local article and section links, folder metadata, UI value types, site settings and referenced PNG assets. The historical wiki retains its original Markdown conventions. To run the same check in the public repository, use Python 3.9 or later and run `python3 -I scripts/check_content.py` from its root (`py -3 -I scripts/check_content.py` on Windows). The check uses the Python standard library. [Editorial check](scripts/check_content.py)

## Publish content changes

1. In **Cloudflare → Workers & Pages**, open the Pages project connected to `filobot/docs-frontend`. Go to **Settings → Build → Add deploy hook**, give the hook a name such as `docs-content`, choose `main` as **Branch to build** and copy the generated URL. [Cloudflare Pages deploy hooks](https://developers.cloudflare.com/pages/configuration/deploy-hooks/)
2. In **filobot/docs → Settings → Secrets and variables → Actions → Repository secrets**, choose **New repository secret**. Set **Name** to `PAGES_DEPLOY_HOOK_URL`, paste the complete URL under **Secret** and save. Anyone with this URL can request a build. [Repository secrets](https://github.com/filobot/docs/settings/secrets/actions)
3. Merge an editorial change into `docs-v2`, or select a **Rebuild documentation** run from that branch in the past 30 days and choose **Re-run all jobs**. Open the new run summary in Actions. The message `Cloudflare Pages accepted the request` confirms receipt. `Publication skipped` means the repository secret is missing. In **Pages → Deployments**, check that the `main` build finished successfully and open the published page. [Workflow history](https://github.com/filobot/docs/actions) · [Rerun a GitHub Actions workflow](https://docs.github.com/en/actions/managing-workflow-runs-and-deployments/managing-workflow-runs/re-running-workflows-and-jobs)

The workflow requests a frontend build when a matching content or configuration change is merged, including Weblate translation pull requests. Other `docs-v*` branches and `main` can publish changes when they contain this workflow. For an edit to the historical wiki on `main`, request a build in Pages. [Publication workflow](.github/workflows/rebuild-documentation.yml)
