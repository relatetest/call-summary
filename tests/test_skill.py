"""The skill as an agent will load it: its front matter, the files it names, its two scripts, the version."""
import json
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, "skills", "call-summary")


def text(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def run(script, *args):
    return subprocess.run([sys.executable, "-I", "-X", "utf8", os.path.join(SKILL, "scripts", script), *args],
                          capture_output=True, text=True, encoding="utf-8")


class FrontMatter(unittest.TestCase):
    def test_name_and_description(self):
        front = text("skills", "call-summary", "SKILL.md").split("---\n")[1]
        self.assertIn("name: call-summary\n", front)
        body = front.split("description: >-\n")[1]
        description = " ".join(line.strip() for line in body.splitlines() if line.startswith("  "))
        self.assertGreater(len(description), 100)
        self.assertLessEqual(len(description), 1024)  # the Agent Skills limit


class Files(unittest.TestCase):
    def test_every_named_file_is_there(self):
        named = set()
        for root, _, names in os.walk(SKILL):
            for name in names:
                if name.endswith(".md"):
                    with open(os.path.join(root, name), encoding="utf-8") as f:
                        named |= set(re.findall(r"(?:scripts|references)/[\w-]+\.\w+", f.read()))
        self.assertGreaterEqual(len(named), 4)
        for rel in named:
            self.assertTrue(os.path.isfile(os.path.join(SKILL, *rel.split("/"))), rel)

    def test_install_page_takes_this_folder(self):
        self.assertIn("skills\\call-summary", text("INSTALL.md"))
        self.assertIn("skills/call-summary", text("INSTALL.md"))

    def test_no_personal_paths(self):
        for root, dirs, names in os.walk(ROOT):
            dirs[:] = [d for d in dirs if d not in (".git", "__pycache__", "tests")]
            for name in names:
                with open(os.path.join(root, name), encoding="utf-8") as f:
                    found = re.search(r"C:\\Users\\(?!<)|/Users/(?!me/)[a-z]|/home/[a-z]", f.read())
                self.assertIsNone(found, name)


class Scripts(unittest.TestCase):
    def test_check_text_passes_plain_text(self):
        r = run("check_text.py", "--text", "Гость сказал, что запуск перенесли на пятницу.")
        self.assertEqual((r.returncode, r.stdout.strip()), (0, "0 findings"), r.stderr)

    def test_check_text_finds_stock_phrases_and_signs(self):
        r = run("check_text.py", "--text", "Это не просто запуск, а «событие» — важно отметить.")
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertIn("5 findings", r.stdout)

    def test_frames_help_needs_no_packages(self):
        r = run("frames.py", "--help")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("--every", r.stdout)


class Version(unittest.TestCase):
    def test_plugin_and_changelog_agree(self):
        version = json.loads(text(".claude-plugin", "plugin.json"))["version"]
        self.assertEqual(re.search(r"^## (\d+\.\d+\.\d+)", text("CHANGELOG.md"), re.M).group(1), version)


if __name__ == "__main__":
    unittest.main()
