"""Check a Filo documentation checkout using Python's standard library."""

import argparse
import json
import posixpath
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote, urlsplit


LOCALE = re.compile(r"[A-Za-z]{2,3}(?:-[A-Za-z0-9]{2,8})*")
FILENAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\.md")
COLOR = re.compile(r"#(?:[a-fA-F0-9]{3}|[a-fA-F0-9]{6})")
EXPLICIT_ANCHOR = re.compile(r"\s+\{#([a-z0-9][a-z0-9-]*)\}\s*$")
INLINE_LINK = re.compile(r"""(?<!!)\[[^\]\n]*\]\(\s*(?:<([^>\n]+)>|([^\s()]+))(?:\s+["'][^"']*["'])?\s*\)""")
IMAGE = re.compile(r"""!\[[^\]\n]*\]\(\s*(?:<([^>\n]+)>|([^\s()]+))(?:\s+["'][^"']*["'])?\s*\)""")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
CHAT_FENCE = re.compile(r"^ {0,3}(?:`{3,}|~{3,})\s*discord-message\s*$")
CHAT_LINE = re.compile(r"^( *)((?:- +)*)([^\s:#\"'][^:]*):(?:\s+(.*?))?\s*$")
CHAT_KEYS = {"channel", "messages", "author", "by", "command", "text", "embed", "color", "title", "fields", "name", "value",
             "inline", "footer", "server", "date", "buttons", "label", "style", "menu"}
CHAT_VALUES = {"color": {"main", "info", "warning", "error", "yellow", "green", "warn", "kick", "ban", "mute", "timeout"},
               "style": {"primary", "secondary", "success", "danger", "link"}, "inline": {"true", "false"}}
THEME_KEYS = {"ink", "text", "muted", "faint", "line", "rail", "blue", "pale", "white"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def inside(root, path):
    """Refuse symlinks before opening any candidate-controlled file."""
    for parent in (path, *path.parents):
        if parent == root:
            return path
        require(not parent.is_symlink(), f"{parent}: expected a repository file or directory")
    raise ValueError(f"{path}: outside the documentation checkout")


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def read_object(root, path):
    try:
        value = json.loads(inside(root, path).read_text(encoding="utf-8-sig"), object_pairs_hook=unique_keys)
        require(isinstance(value, dict), "expected a JSON object")
        return value
    except (ValueError, OSError) as exc:
        raise ValueError(f"{path.relative_to(root)}: {exc}") from exc


def valid_path(value):
    return (nonempty(value) and not re.search(r"[\\\x00-\x1f]", value)
            and all(part not in ("", ".", "..") for part in value.split("/")))


def https_url(value):
    if not isinstance(value, str):
        return False
    parsed = urlsplit(value)
    return parsed.scheme == "https" and bool(parsed.hostname) and parsed.username is None and parsed.password is None


def folder_file(data, source):
    for key, value in data.items():
        require(valid_path(key), f"invalid folder path {key!r}")
        if isinstance(value, str):
            require(len(value.splitlines()) <= 1 and (not source or nonempty(value)), f"{key}: expected a single-line folder label")
            continue
        require(isinstance(value, dict), f"{key}: expected a string or a folder object")
        if "label" in value:
            require(isinstance(value["label"], str) and len(value["label"].splitlines()) <= 1
                    and (not source or nonempty(value["label"])), f"{key}: invalid label")
        if not source:
            continue
        require(not value.keys() - {"label", "icon", "tone", "tint", "line", "order"}, f"{key}: unknown folder option")
        if "icon" in value:
            require(nonempty(value["icon"]) and len(value["icon"].splitlines()) == 1, f"{key}: invalid icon name")
        for field in ("tone", "tint", "line"):
            if field in value:
                require(isinstance(value[field], str) and COLOR.fullmatch(value[field]), f"{key}.{field}: expected #RGB or #RRGGBB")
        if "order" in value:
            require(type(value["order"]) is int and value["order"] >= 0, f"{key}.order: expected a nonnegative integer")


def check_png(root, filename):
    require(valid_path(filename) and filename.startswith("assets/") and filename.lower().endswith(".png") and ":" not in filename,
            f"{filename}: expected a relative PNG path under assets/")
    with inside(root, root / filename).open("rb") as picture:
        header = picture.read(24)
    require(len(header) == 24 and header[:8] == b"\x89PNG\r\n\x1a\n" and header[12:16] == b"IHDR"
            and int.from_bytes(header[16:20], "big") and int.from_bytes(header[20:24], "big"), f"{filename}: invalid PNG header")


def site_settings(root, data, known_pages):
    require(not data.keys() - {"name", "startPage", "githubUrl", "links", "assets", "theme"}, "unknown site setting")
    if "name" in data:
        require(nonempty(data["name"]), "expected a nonempty site name")
    if "startPage" in data:
        require(valid_path(data["startPage"]) and resolve_page(data["startPage"], known_pages), "startPage must identify an English guide")
    if "githubUrl" in data:
        require(data["githubUrl"] == "" or https_url(data["githubUrl"]), "githubUrl must be empty or an HTTPS URL")

    links = data.get("links", [])
    require(isinstance(links, list), "links must be an array")
    link_ids = set()
    for entry in links:
        require(isinstance(entry, dict), "expected a link object")
        key = entry.get("id")
        require(isinstance(key, str) and re.fullmatch(r"[a-z][a-z0-9-]*", key) and key not in link_ids, "invalid or repeated link id")
        require(https_url(entry.get("href")) and nonempty(entry.get("label")) and nonempty(entry.get("icon")), f"{key}: expected label, icon and HTTPS href")
        link_ids.add(key)

    theme = data.get("theme", {})
    require(isinstance(theme, dict) and not theme.keys() - THEME_KEYS, "unknown theme color")
    for key, color in theme.items():
        require(isinstance(color, str) and COLOR.fullmatch(color), f"theme.{key}: expected #RGB or #RRGGBB")

    assets = data.get("assets", {})
    require(isinstance(assets, dict) and not assets.keys() - {"logo", "hero", "favicon"}, "unknown asset role")
    for filename in assets.values():
        check_png(root, filename)
    return link_ids


def social_settings(data):
    require(not data.keys() - {"siteName", "account", "image", "imageAlt", "color"}, "unknown social setting")
    for key in ("siteName", "imageAlt"):
        if key in data:
            require(nonempty(data[key]) and not any(unicodedata.category(c) in {"Cc", "Zl", "Zp"} for c in data[key]),
                    f"{key}: expected a single-line label")
    if "account" in data:
        require(isinstance(data["account"], str) and re.fullmatch(r"@[a-zA-Z0-9_]{1,15}", data["account"]),
                "account: expected a handle such as @FiloDiscord")
    if "image" in data:
        require(isinstance(data["image"], str) and not re.search(r"[\\\s]", data["image"]) and https_url(data["image"]),
                "image: expected an absolute HTTPS image URL without credentials")
    if "color" in data:
        require(isinstance(data["color"], str) and re.fullmatch(r"#[a-fA-F0-9]{6}", data["color"]),
                "color: expected #RRGGBB")


def ui_file(data):
    for key, item in data.items():
        if key in {"groups", "summaries", "links"}:
            require(isinstance(item, dict) and all(isinstance(v, str) for v in item.values()), f"{key}: expected a dictionary of labels")
            for identifier in item:
                require(valid_path(identifier) if key != "links" else re.fullmatch(r"[a-z][a-z0-9-]*", identifier),
                        f"{key}: invalid identifier {identifier!r}")
        else:
            require(isinstance(item, str), f"{key}: expected interface text")


def heading_id(text):
    text = unicodedata.normalize("NFKD", text.lower().replace("**", ""))
    text = "".join(c if c.isalnum() else "-" for c in text if not unicodedata.category(c).startswith("M"))
    return re.sub("-+", "-", text).strip("-")


def discord_message(lines):
    """Catch misspelled properties early. The reader parses the YAML in full when it builds the site."""
    require(any(line.strip() for line in lines), "empty discord-message block")
    literal = None  # Column of a property whose text continues on the lines below it.
    for line in lines:
        if not line.strip():
            continue
        require("\t" not in line, "discord-message: indent with spaces")
        if literal is not None and len(line) - len(line.lstrip()) > literal:
            continue
        literal = None
        entry = CHAT_LINE.match(line)
        if not entry:
            continue
        key, value = entry[3], (entry[4] or "").strip("\"'")
        require(key in CHAT_KEYS, f"discord-message: unknown property {key!r}")
        require(key not in CHAT_VALUES or value in CHAT_VALUES[key], f"discord-message: unknown {key} {value!r}")
        if key not in {"messages", "embed", "fields", "buttons"}:
            literal = len(entry[1]) + len(entry[2])


def article(root, path, source):
    raw = inside(root, path).read_text(encoding="utf-8-sig")
    if not raw.strip() and not source:
        return None  # The public reader falls back to English for empty translations.
    lines = raw.splitlines()
    if lines and lines[0].rstrip() == "---":
        closing = next((i for i in range(1, len(lines)) if lines[i].rstrip() in ("---", "...")), None)
        require(closing is not None, "unterminated YAML header")
        lines = lines[closing + 1:]

    first = next((i for i, line in enumerate(lines) if line.strip()), len(lines))
    require(first < len(lines), "missing title")
    if re.match(r"^ {0,3}#\s+\S", lines[first]):
        start = first + 1
    else:
        require(first + 1 < len(lines) and re.fullmatch(r" {0,3}=+\s*", lines[first + 1]), "expected a level-one title")
        start = first + 2
    summary = next((line for line in lines[start:] if line.strip()), "")
    require(summary and not re.match(r"^ {0,3}(?:#{1,6}\s|[>|]|[-*+]\s|\d+\.\s|`{3,}|~{3,})", summary), "add a summary paragraph below the title")

    anchors, links = set(), []
    fence, chat = None, None
    for i, line in enumerate(lines[start:], start):
        marker = FENCE.match(line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not line[marker.end():].strip():
                if chat is not None:
                    discord_message(chat)
                fence, chat = None, None
            elif chat is not None:
                chat.append(line)
            continue
        if marker:
            fence, chat = marker[1], [] if CHAT_FENCE.match(line) else None
            continue
        if line.startswith(("    ", "\t")):
            continue
        heading = re.match(r"^ {0,3}(#{1,6})\s+(.+?)\s*#*\s*$", line)
        title = heading[2] if heading else None
        depth = len(heading[1]) if heading else None
        if i > start and re.fullmatch(r" {0,3}-{2,}\s*", line) and lines[i - 1].strip():
            title, depth = lines[i - 1].strip(), 2
        if title:
            require(depth != 1, "an article has only one level-one title")
            explicit = EXPLICIT_ANCHOR.search(title)
            anchor = explicit[1] if explicit else heading_id(title)
            require(anchor and anchor not in anchors, f"ambiguous section anchor {anchor!r}")
            anchors.add(anchor)
        visible = re.sub(r"(`+).*?\1", "", line)
        image = IMAGE.fullmatch(visible.strip())
        if image:
            relative = unquote(image[1] or image[2])
            filename = posixpath.normpath(posixpath.join(path.parent.relative_to(root).as_posix(), relative))
            check_png(root, filename)
        links.extend(match[1] or match[2] for match in INLINE_LINK.finditer(visible))
    require(fence is None, "unclosed fenced code block")
    return anchors, links


def resolve_page(slug, pages):
    if slug in pages:
        return slug
    if "/" not in slug:
        matches = [p for p in pages if p.rsplit("/", 1)[-1] == slug]
        if len(matches) == 1:
            return matches[0]
    return None


def article_links(locale, original, localized):
    for slug, page in localized.items():
        if page is None:
            continue
        for href in page[1]:
            url = urlsplit(href)
            if url.scheme in ("https", "http", "mailto"):
                continue
            require(not url.scheme and not url.netloc and not url.query, f"{locale}/{slug}.md: unsupported link {href!r}")
            parts = [unquote(p) for p in url.path.split("/")]
            require(not any("/" in p or "\\" in p for p in parts), f"{locale}/{slug}.md: invalid encoded separator in {href!r}")
            authored = "/".join(parts)
            candidate = posixpath.normpath(posixpath.join(posixpath.dirname(slug), authored)).lstrip("/") if authored else slug
            candidate = candidate.removesuffix(".md")
            target = resolve_page(candidate, original)
            if not target and "/" not in authored:
                target = resolve_page(authored.removesuffix(".md"), original)
            require(target, f"{locale}/{slug}.md: missing or ambiguous article {href!r}")
            target_page = localized.get(target) or original[target]
            require(not url.fragment or unquote(url.fragment) in target_page[0], f"{locale}/{slug}.md: missing section in {href!r}")


def check(root):
    manifest = read_object(root, root / "locales.json")
    require(manifest.get("sourceLocale") == "en-US", "locales.json: en-US is the editorial source")
    locales = manifest.get("locales")
    require(isinstance(locales, list) and locales, "locales.json: expected a nonempty locales array")
    pages = {}
    interfaces = {}
    for item in locales:
        require(isinstance(item, dict) and isinstance(item.get("code"), str) and LOCALE.fullmatch(item["code"])
                and nonempty(item.get("name")), "locales.json: expected a locale code and a display name")
        locale = item["code"]
        require(locale not in pages, f"locales.json: duplicate locale {locale}")
        directory = inside(root, root / locale)
        pages[locale] = {}
        for file in sorted(directory.rglob("*.md")):
            require(FILENAME.fullmatch(file.name), f"{file.relative_to(root)}: use a lowercase kebab-case filename")
            try:
                slug = file.relative_to(directory).with_suffix("").as_posix()
                require(slug.split("/")[0] != "branches", "reserved edition path")
                pages[locale][slug] = article(root, file, locale == "en-US")
            except ValueError as exc:
                raise ValueError(f"{file.relative_to(root)}: {exc}") from exc
        for name, validator in (("folders.json", lambda data: folder_file(data, locale == "en-US")), ("ui.json", ui_file)):
            file = inside(root, directory / name)
            if file.exists():
                try:
                    settings = read_object(root, file)
                    validator(settings)
                    if name == "ui.json":
                        interfaces[locale] = settings
                except ValueError as exc:
                    raise ValueError(f"{locale}/{name}: {exc}") from exc
    original = pages.get("en-US")
    require(original, "en-US/: expected at least one original guide")
    for locale, entries in pages.items():
        require(not entries.keys() - original.keys(), f"{locale}/: translation without a matching en-US guide")
        article_links(locale, original, entries)
    social = inside(root, root / "social.json")
    if social.exists():
        settings = read_object(root, social)
        try:
            social_settings(settings)
        except ValueError as exc:
            raise ValueError(f"social.json: {exc}") from exc
    site = inside(root, root / "site.json")
    if site.exists():
        try:
            settings = read_object(root, site)
            link_ids = site_settings(root, settings, original)
        except (ValueError, OSError) as exc:
            raise ValueError(f"site.json: {exc}") from exc
        if "links" in settings:
            for locale, interface in interfaces.items():
                unknown = set(interface.get("links", {})) - link_ids
                require(not unknown, f"{locale}/ui.json: link IDs missing from site.json: {sorted(unknown)}")
    if "en-US" in interfaces:
        english = interfaces["en-US"]
        for locale, interface in interfaces.items():
            unknown = interface.keys() - english.keys()
            require(not unknown, f"{locale}/ui.json: keys missing from the English UI: {sorted(unknown)}")
    print(f"Checked {len(original)} English guides and {len(pages)} declared locales.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path, default=Path.cwd(), nargs="?", help="content repository root")
    try:
        check(parser.parse_args().checkout.resolve())
    except (ValueError, OSError) as error:
        print(f"Documentation check failed: {error}", file=sys.stderr)
        sys.exit(1)
