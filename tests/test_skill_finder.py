import json
import subprocess
import sys
import unittest
from pathlib import Path

from scripts.skill_finder import filter_offline


class OfflineLanguageTests(unittest.TestCase):
    def test_language_is_not_a_substring(self):
        languages = ["C", "C++", "JavaScript", "TypeScript"]
        index = {"entries": [{"lang": lang} for lang in languages]}
        self.assertEqual(filter_offline(index, "", "", "c"), [{"lang": "C"}])
        self.assertEqual(filter_offline(index, "", "", "C++"), [{"lang": "C++"}])

    def test_offline_cli_combines_language_and_track_before_limit(self):
        script = Path(__file__).resolve().parents[1] / "scripts" / "skill_finder.py"
        index = script.parents[1] / "data" / "ecosystem_index.json"
        entries = json.loads(index.read_text(encoding="utf-8"))["entries"]
        expected = [e for e in entries if e["lang"] == "C" and e["track"] == "editing"]
        for args in (["--code-lang", "C"], ["--lang", "c"]):
            with self.subTest(args=args):
                output = subprocess.check_output(
                    [
                        sys.executable,
                        str(script),
                        "--ui-lang",
                        "en",
                        "--format",
                        "json",
                        "--track",
                        "editing",
                        "--limit",
                        "1",
                        *args,
                    ],
                    encoding="utf-8",
                )
                result = json.loads(output)
                self.assertEqual(result["ui_lang"], "en")
                self.assertEqual(result["matched"], len(expected))
                self.assertEqual(result["results"], expected[:1])
