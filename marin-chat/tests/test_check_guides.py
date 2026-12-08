"""The guide check passes on this repo and fails on broken copies of a guide."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "marin-chat/scripts/check_guides.py"


def run(root: Path) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(SCRIPT), str(root)], capture_output=True, text=True)


class CheckGuides(unittest.TestCase):
    def test_this_repo_passes(self):
        result = run(ROOT)
        self.assertEqual(result.returncode, 0, result.stdout)

    def broken(self, change, expected: str):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp) / "skill/guides/documents"
            shutil.copytree(ROOT / "marin-chat/guides/documents", folder)
            data = json.loads((folder / "guide.json").read_text())
            change(data, folder)
            (folder / "guide.json").write_text(json.dumps(data))
            result = run(Path(temp))
            self.assertEqual(result.returncode, 1, result.stdout)
            self.assertIn(expected, result.stdout)

    def test_approval_needs_a_name_and_date(self):
        self.broken(lambda d, f: d.update(status="approved", approvedBy="", approvedOn=""), "needs approvedBy and approvedOn")

    def test_id_matches_folder(self):
        self.broken(lambda d, f: d.update(id="memos"), "does not match the folder")

    def test_unknown_status(self):
        self.broken(lambda d, f: d.update(status="live"), "must be one of")

    def test_long_description(self):
        self.broken(lambda d, f: d.update(description="x" * 61), "longer than 60")

    def test_missing_file(self):
        self.broken(lambda d, f: (f / "steps/run.md").unlink(), "does not exist")

    def test_unused_file(self):
        self.broken(lambda d, f: (f / "steps/old.md").write_text("Old"), "is not used")

    def test_missing_include(self):
        self.broken(lambda d, f: (f / "steps/run.md").write_text("<!-- include: none.md -->\n"), "is not a file of this skill")

    def test_prompt_needs_a_title(self):
        self.broken(lambda d, f: d["steps"][1]["prompts"][0].pop("title"), "is missing title")

    def test_long_prompt(self):
        self.broken(lambda d, f: (f / "prompts/documents.md").write_text("x" * 7001), "the limit is 7000")


if __name__ == "__main__":
    unittest.main()
