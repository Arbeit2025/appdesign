import json
import subprocess
import sys
import unittest
from pathlib import Path
from bot.label_logic import triage_issue, triage_pr, size_label

class TestGitHubBot(unittest.TestCase):
    def test_issue_labels(self):
        self.assertIn("bug", triage_issue("配色の不具合", "コントラストの不具合が生じる状況を再現できました").labels)
        self.assertIn("needs-info", triage_issue("不具合").labels)
        self.assertNotIn("needs-info", triage_issue("教えて").labels)
    def test_pr_labels(self):
        plan=triage_pr("README", ["README.md", "test_githubbot.py", ".github/labeler.yml"], 80)
        self.assertEqual(set(plan.labels), {"documentation", "tests", "ci", "size/M"})
    def test_size_boundaries(self):
        self.assertEqual([size_label(n) for n in (50, 51, 200, 201, 500, 501)], ["size/S", "size/M", "size/M", "size/L", "size/L", "size/XL"])
    def test_cli_and_canonical_labels(self):
        raw=subprocess.check_output([sys.executable, "-m", "bot.triage", "--kind","pr","--title","documentation","--files","README.md,test_githubbot.py","--lines","80"], text=True)
        plan=json.loads(raw)
        canonical={x["name"] for x in json.loads(Path(".github/labels.json").read_text(encoding="utf-8"))}
        self.assertEqual(set(plan["labels"]), {"documentation","tests","size/M"})
        self.assertTrue(set(plan["labels"]) <= canonical)

if __name__=="__main__":
    unittest.main()
