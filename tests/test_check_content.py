"""Regression checks for the public editorial validator. Run with Python's unittest."""

import base64
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


VALIDATOR = Path(__file__).resolve().parents[1] / "scripts" / "check_content.py"


class EditorialChecks(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.put("locales.json", {"sourceLocale": "en-US", "locales": [
            {"code": "en-US", "name": "English"}, {"code": "es-ES", "name": "Español"}]})
        self.put("en-US/introduction.md", "# Introduction\n\nRead [setup](folder/setup.md#configuration).\n")
        self.put("en-US/folder/setup.md", "---\nicon: BookOpen\n...\n# Setup\n\nSummary.\n\n## Configure {#configuration}\n")
        self.put("en-US/other/setup.md", "# Other setup\n\nSummary.\n")
        self.put("es-ES/introduction.md", "# Introducción\n\n[Configuración](folder/setup.md#configuration).\n")
        self.put("en-US/folders.json", {"folder": {"label": "Folder", "icon": "layers", "order": 0}})
        self.put("es-ES/folders.json", {"folder": {"label": "Carpeta"}})
        self.put("assets/logo.png", base64.b64decode(
            "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+jRZkAAAAASUVORK5CYII="))
        self.put("site.json", {"startPage": "introduction", "assets": {"logo": "assets/logo.png"},
                               "links": [{"id": "home", "label": "Home", "href": "https://filo.gg/", "icon": "Home"}]})
        self.put("en-US/ui.json", {"links": {"home": "Home"}})
        self.put("es-ES/ui.json", {"links": {"home": "Inicio"}})
        self.put("en-US/legacy/guide.md", "# Archived guide\n\nAn older illustration.\n\n![Example](../../assets/logo.png)\n")

    def put(self, name, value):
        file = self.root / name
        file.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(value, bytes):
            file.write_bytes(value)
        else:
            file.write_text(value if isinstance(value, str) else json.dumps(value), encoding="utf-8")

    def run_check(self):
        return subprocess.run([sys.executable, "-I", str(VALIDATOR), str(self.root)],
                              text=True, capture_output=True, check=False)

    def test_partial_translation_and_archived_files(self):
        result = self.run_check()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_archived_guides_use_the_same_asset_checks(self):
        self.put("en-US/legacy/guide.md", "# Archived guide\n\nOld instructions.\n\n![Example](../../assets/missing.png)\n")
        result = self.run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing.png", result.stderr)

    def test_social_cards_accept_partial_settings_and_report_invalid_fields(self):
        self.put("social.json", {"siteName": "Filo", "account": "@FiloDiscord", "color": "#67B5E6"})
        result = self.run_check()
        self.assertEqual(result.returncode, 0, result.stderr)
        for field, value in [("image", "https://name:password@cdn.example.org/picture.png"),
                             ("account", "FiloDiscord"), ("imageAlt", ""), ("color", "#abc"), ("unknown", "value")]:
            with self.subTest(field=field):
                self.put("social.json", {field: value})
                result = self.run_check()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("social.json", result.stderr)

    def test_invalid_markup_and_navigation(self):
        file = "en-US/introduction.md"
        for text, error in [
            ("No title\n", "level-one title"),
            ("---\nicon: layers\n# Unclosed\n", "YAML header"),
            ("# One\n\n## Section\n", "summary paragraph"),
            ("# One\n\nSummary.\n\n```\n", "unclosed fenced code"),
            ("# One\n\n[Broken](folder/setup.md#lost)\n", "missing section"),
            ("# One\n\n[Broken](setup.md)\n", "ambiguous article"),
            ("# One\n\n[Broken](../../another-page.md)\n", "missing or ambiguous"),
        ]:
            with self.subTest(error=error):
                self.put(file, text)
                result = self.run_check()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(error, result.stderr)

    def test_discord_messages(self):
        file = "en-US/introduction.md"
        page = "# One\n\nSummary.\n\n```discord-message\n{}\n```\n"
        for block in [
            "by: User\ncommand: /ban\nembed:\n  color: ban\n  text: |\n    First line\n\n    Reason: spam\n  footer: Case 12",
            "embed:\n  color: yellow\n  text: \"**[Zed](#)** (12)\"\n  server: Night Owls\n  date: Today at 10:24\nbuttons:\n  - label: Contact us\n    style: link",
            "channel: general\nmessages:\n  - author: Zed\n    text: Hi\n  - buttons:\n      - label: Approve\n        style: success",
        ]:
            self.put(file, page.format(block))
            result = self.run_check()
            self.assertEqual(result.returncode, 0, result.stderr)
        for block, error in [
            ("", "empty discord-message"),
            ("autor: Zed\ntext: Hi", "unknown property 'autor'"),
            ("embed:\n  color: pink", "unknown color 'pink'"),
            ("buttons:\n  - label: Go\n    style: big", "unknown style 'big'"),
            ("embed:\n\ttext: Hi", "indent with spaces"),
        ]:
            with self.subTest(error=error):
                self.put(file, page.format(block))
                result = self.run_check()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(error, result.stderr)

    def test_invalid_configuration(self):
        for name, value, error in [
            ("en-US/folders.json", {"folder": {"order": -1}}, "nonnegative integer"),
            ("en-US/folders.json", {"folder": {"tone": "pink"}}, "expected #RGB"),
            ("site.json", {"assets": {"logo": "other/logo.png"}}, "under assets/"),
            ("site.json", {"links": [{"id": "home", "href": "http://filo.gg/"}]}, "HTTPS href"),
            ("site.json", {"startPage": "missing"}, "startPage"),
            ("assets/logo.png", b"not-a-png", "invalid PNG"),
            ("es-ES/ui.json", {"links": {"outdated": "Inicio"}}, "link IDs missing"),
            ("es-ES/ui.json", {"links": []}, "dictionary of labels"),
            ("locales.json", {"sourceLocale": "es-ES", "locales": []}, "en-US is the editorial source"),
            ("en-US/folders.json", '{"folder":"A","folder":"B"}', "duplicate JSON key"),
        ]:
            with self.subTest(name=name, error=error):
                original = (self.root / name).read_bytes()
                self.put(name, value)
                result = self.run_check()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(error, result.stderr)
                self.put(name, original)


if __name__ == "__main__":
    unittest.main()
