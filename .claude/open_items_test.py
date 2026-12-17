"""python3 ~/.claude/open_items_test.py: the tab, the page header and the record show one number."""
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import open_items  # noqa: E402

DOC = "# T\n\n## Open\n\n{}## Offers\n\n{}## Your checks\n\n**9. look**\n"
URL = "https://claude.ai/artifact/abc"


class T(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.addCleanup(self.t.cleanup)
        self.home = self.t.name
        self.repo = os.path.join(self.home, "repo")
        os.makedirs(os.path.join(self.home, ".claude"))
        subprocess.run(["git", "init", "-q", self.repo], check=True)
        self.reg = os.path.join(self.home, ".claude", "open-items-pages.json")
        self.page = os.path.join(self.home, "index.html")

    def doc(self, n_open, n_offers):
        with open(os.path.join(self.repo, "OPEN-QUESTIONS.md"), "w") as f:
            f.write(DOC.format("**1. a?** b\n\n" * n_open, "**2.** c\n\n" * n_offers))

    def publish(self):
        subprocess.run([sys.executable, HERE + "/questions-page.py",
                        self.repo + "/OPEN-QUESTIONS.md", self.page],
                       check=True, capture_output=True)
        self.record()

    def record(self):
        event = {"cwd": self.repo, "tool_response": f'{{"url": "{URL}", "title": "X Open Items"}}',
                 "tool_input": {"title": "X Open Items",
                                "files": [{"as": "index.html", "path": self.page}]}}
        subprocess.run([sys.executable, HERE + "/hooks/open-items-page.py", "record"], check=True,
                       input=json.dumps(event), text=True, env={**os.environ, "HOME": self.home})

    def label(self):
        return open_items.label(self.repo, self.reg)

    def test_tab_and_page_show_the_same_number(self):
        self.doc(1, 2)
        self.publish()
        self.assertEqual(self.label(), ("3", URL))
        with open(self.page) as f:
            self.assertIn(">3 open<", f.read())

    def test_a_change_not_on_the_page_keeps_the_pages_number_with_a_star(self):
        self.doc(0, 0)
        self.publish()
        self.assertEqual(self.label(), ("", URL))
        self.doc(0, 5)
        self.assertEqual(self.label(), ("0*", URL))
        self.publish()
        self.assertEqual(self.label(), ("5", URL))

    def test_a_doc_edited_between_render_and_publish(self):
        self.doc(1, 0)
        self.publish()
        self.doc(2, 0)
        self.record()  # the page sent still says 1
        self.assertEqual(self.label(), ("1*", URL))

    def test_no_recorded_count_falls_back_to_the_doc(self):
        self.doc(1, 1)
        self.assertEqual(self.label(), ("2", ""))


if __name__ == "__main__":
    unittest.main()
