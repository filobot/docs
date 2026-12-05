# Weblate and GitHub

US English is the editorial source. Write guides, folder labels and interface text under `en-US/` on the `docs-v2` branch of `filobot/docs`. Weblate manages translations and returns them to the same relative paths under each target locale, such as `es-ES/` and `zh-TW/`. To maintain a different Git branch independently, configure its own repository-owning component and matching linked components. The frontend builds the published files into the reader and search index.

## Connect the documentation project

1. Connect the `filobot/docs` repository using the Weblate GitHub App. Select the `docs-v2` branch, configure the GitHub pull request workflow and enable pushing after Weblate commits. The app forwards repository events to Weblate. [GitHub notifications](https://docs.weblate.org/en/latest/admin/code-hosting.html#github-notifications)
2. Create the initial `getting-started` component with the settings below. Add Spanish (Spain) and Traditional Chinese (Taiwan) as target languages. The existing wiki translations share identical paths below `es-ES/legacy/` and `zh-TW/legacy/`. The locale directory names come from Filo’s website manifest. [Filo website locales](https://github.com/filobot/translate/blob/892f369363b3504d3d91e6c8c4713d85c63b80e5/manifest.json)
3. On the component that owns the repository, install **Component discovery** using `discovery.json`, or edit the existing add-on. The instance must support **Define the file mask** for discovery from English sources alone. Check the preview and confirm the masks. Install **Add missing languages** to make the project’s target languages available to newly discovered guides. [Discovery configuration](discovery.json) · [Source-file discovery](https://docs.weblate.org/en/latest/admin/addons.html#discovering-components-without-translation-files) · [Language synchronization](https://docs.weblate.org/en/latest/admin/addons.html#add-missing-languages)
4. Configure the machine translation service the team will use. For **Automatic translation**, choose **Machine translation**, select that service, use the query `state:empty OR is:needs-editing` and choose **Add as translation**. Apply the read-only rules for nonlinguistic folder settings described below before enabling automatic translation on that component. Review the Spanish wording in the resulting pull request. [Automatic translation](https://docs.weblate.org/en/latest/admin/addons.html#automatic-translation)
5. After merging an English or translated change, check that the repository webhook requests a production build of `filobot/docs-frontend`. [Publishing instructions](../README.md#publish-content-changes)

| Initial component setting | Value |
| --- | --- |
| Source language | English (United States) |
| File format | Markdown file (`markdown`) |
| File mask | `*/essentials/getting-started.md` |
| Monolingual base and template for new translations | `en-US/essentials/getting-started.md` |
| Language code style | **BCP style using hyphen as a separator, including country code**. Preserve both the hyphen and the region in locale paths. [Weblate setting](https://docs.weblate.org/en/latest/admin/projects.html#language-code-style) |
| Language filter | `^(en-US\|es-ES\|zh-TW)$` |

Weblate extracts translatable units from source Markdown and reconstructs the target file. When connecting an existing repository, use the checked-in Spanish guides to review the first generated pull request, then maintain translations in Weblate. Edits made directly to translated Markdown may not import reliably. [Weblate Markdown format](https://docs.weblate.org/en/latest/formats/markdown.html)

## Update existing components after moving the locale directories

1. Merge outstanding translation pull requests that still write under the earlier `content/` prefix. Commit and push any pending Weblate work on the repository-owning component before moving those files.
2. After the move is merged, update the owner’s checkout with **Repository maintenance → Update**. Keep the existing component identifiers, repository and branch. Remove `content/` from `filemask`, `template` and `new_base` on the owner, each existing Markdown component and the `folders` component. The tables here show the paths for the current layout. [Component settings](https://docs.weblate.org/en/latest/admin/projects.html#component-configuration) · [Repository maintenance](https://docs.weblate.org/en/latest/admin/continuous.html#repository-maintenance)
3. Edit the existing **Component discovery** add-on. Load the current settings and check that its preview shows the same articles with their new file masks. Retaining those components and their identifiers preserves their translation history. [Discovery configuration](discovery.json)
4. Choose **Repository maintenance → Rescan**. Inspect the base file and file mask for a guide and for `folders.json`. The base path should start with `en-US/` and each mask with `*/`. The next Spanish translation pull request should write under `es-ES/`. [Weblate component API](https://docs.weblate.org/en/latest/api.html#components)

## Folder labels and icons

Create a monolingual component with the slug `folders`. For **Source code repository**, use the internal URL of the component that owns the Markdown checkout, for example `weblate://<project>/getting-started` with the actual project and component slugs. This shares the `filobot/docs` Git checkout, the `docs-v2` branch and its pull request destination. [Weblate internal URLs](https://docs.weblate.org/en/latest/vcs.html#internal-urls)

| Setting | Value |
| --- | --- |
| File format (`file_format`) | **JSON file** (`json`) |
| File mask (`filemask`) | `*/folders.json` |
| Monolingual base (`template`) | `en-US/folders.json` |
| Template for new translations (`new_base`) | `en-US/folders.json` |
| Languages | Apply the same source, target language, BCP style and file filter as the guides. |

The full directory path is a literal JSON key, for example `moderation/modules`. With an object value, the English unit `moderation/modules.label` carries the folder’s visible text and `moderation/modules.icon` carries a Lucide identifier. The target file uses the same path and an object containing the translated `label`. See the Spanish folder file for a translated example. The reader always takes `icon`, `tone`, `tint`, `line` and `order` from English, even if a generated target contains copies of those fields. [Source settings](../en-US/folders.json) · [Spanish labels](../es-ES/folders.json) · [Weblate JSON formats](https://docs.weblate.org/en/latest/formats/json.html)

When upgrading a plain string, move the English text into the new object’s `label` field at the same path. Weblate will see a new key, for example `moderation.label` in place of `moderation`. Preserve the existing translated wording under that new key when migrating, rescan, and check the new label in Weblate before merging its pull request. Paths using the older string value remain supported. Use matching string values for those paths in translations or matching `label` fields for the object form.

To protect metadata, first search within the `folders` component for `key:r"[.](icon|tone|tint|line|order)$"`. The search should match metadata keys such as `.icon` and leave every `.label` editable. Install **Bulk edit** on this component using the same query. Under **Source flags → Add flags**, enter `read-only` and leave the state unchanged. This source flag applies to translations in every language and the add-on runs again on component updates. Plain JSON has no in-file read-only marker. Apply this setting in Weblate and confirm that a label is editable and an icon identifier is locked. [Weblate bulk-edit add-on](https://docs.weblate.org/en/latest/admin/addons.html#bulk-edit) · [Translation flags](https://docs.weblate.org/en/latest/admin/checks.html#customizing-behavior-using-flags)

With authorized API access, `GET /api/components/<project>/folders/` shows the configured component and file mask. Check that the generated translation update targets the correct locale directory. [Weblate component API](https://docs.weblate.org/en/latest/api.html#components)

## Interface text

Create a separate monolingual `ui` component in the same documentation project. Set **Source code repository** to the same `weblate://<project>/getting-started` owner in the public `filobot/docs` repository. Use **JSON file** (`json`), `*/ui.json` for the file mask and `en-US/ui.json` for both the monolingual base and the template for new languages. Set `en-US` as source and use the same language filter and BCP code style. Spanish translations go to `es-ES/ui.json` on `docs-v2`. Check the Git destination of any older interface component before enabling pushes from the new component, and retire the old component’s push automation if it has been superseded.

Keep interface keys stable, including category paths inside `summaries` and link IDs inside `links`. Translate their displayed text. The English site configuration holds the brand, link destinations, start guide and main palette. It is edited in GitHub. [English interface](../en-US/ui.json) · [Site configuration](../site.json)

## Add another language

Add its BCP 47 code and display name to `locales.json`, enable it in Weblate and expand the language filter in `discovery.json`, the installed discovery add-on and existing components, including `folders` and `ui`. For Brazilian Portuguese, for example, use `^(en-US|es-ES|zh-TW|pt-BR)$`. Check that Weblate writes into `pt-BR/` with the capitalization from the manifest. The repository webhook picks up the merged translation in its locale directory. [Locale manifest](../locales.json) · [Discovery settings](discovery.json)

## Check the first update

The discovery capture `component` holds the entire path below `en-US/` without the Markdown extension. It names each discovered component. Its file mask substitutes `*` for the language directory and preserves the remaining path, even if only an English source exists.

| Source under `en-US/` | Discovered file mask |
| --- | --- |
| `overview.md` | `*/overview.md` |
| `moderation/first-steps/setup.md` | `*/moderation/first-steps/setup.md` |
| `music/setup.md` | `*/music/setup.md` |

Update an English sentence and merge it into `docs-v2`. Open the translation pull request and verify that it updates the same guide under `es-ES/`. Check the wording, code blocks and section IDs. For example, the English and Spanish versions of `## Open the setup menu {#setup}` must keep the `setup` anchor. Contributors can use GitHub’s **Preview** tab. With frontend access, `npm run dev` runs the full reader and `npm test` covers new guides, translations and subsequent English edits. [Contributor guide](../en-US/reference/contributing.md)

## What readers see

- All locales share the same public article URL. At `/branches/b-ZG9jcy12Mg/reference/contributing/` on `docs-v2`, for example, the web reader uses its language cookie and the mobile reader uses its saved preference. Without JavaScript, the static HTML is English. Locale directories such as `en-US/` and `es-ES/` are Git paths.
- Until a new translation arrives, the reader displays the English guide with a language notice. When an English article changes, readers using Spanish keep seeing the last published translation until its update is merged. Weblate tracks which individual units need attention.
- An empty or invalid translated article falls back to the full English version. The build log identifies formatting errors in translations.
- Android and iOS bundle an offline edition. On launch, the reader displays its local copy and checks `https://docs.filo.gg/editions.v2.json` for updates. To use another deployment, set `EXPO_PUBLIC_DOCS_CATALOG_URL` to that index’s HTTPS URL. [Mobile catalog](https://github.com/filobot/docs-frontend#readme)
