"""Offline checks for the borrowed skill digest register."""
import importlib.util
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_borrowed_skills.py"
spec = importlib.util.spec_from_file_location("check_borrowed_skills", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class BorrowedSkillsTest(unittest.TestCase):
    def test_review_and_record(self):
        with TemporaryDirectory() as directory:
            registry = Path(directory) / "registry.json"
            registry.write_text(json.dumps([{"local": "skills/example.md", "url": "example"}]))
            with patch.object(module, "fetch_digest", return_value="abc"):
                self.assertEqual(module.main(["--registry", str(registry)]), 1)
                self.assertEqual(module.main(["--registry", str(registry), "--record"]), 0)
                self.assertEqual(module.main(["--registry", str(registry)]), 0)
            self.assertEqual(json.loads(registry.read_text())[0]["sha256"], "abc")

    def test_failure_preserves_registry(self):
        with TemporaryDirectory() as directory:
            registry = Path(directory) / "registry.json"
            original = '[{"local":"skills/example.md","url":"example","sha256":"old"}]'
            registry.write_text(original)
            with patch.object(module, "fetch_digest", side_effect=OSError("offline")):
                self.assertEqual(module.main(["--registry", str(registry), "--record"]), 2)
            self.assertEqual(registry.read_text(), original)


if __name__ == "__main__":
    unittest.main()
