"""Check tracker selection and reporting state using temporary files."""
import importlib.util
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "report_tracker.py"
spec = importlib.util.spec_from_file_location("report_tracker", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class TrackerTest(unittest.TestCase):
    def test_report_once_and_reopen(self):
        with TemporaryDirectory() as directory:
            tracker = Path(directory) / "tracker.md"
            tracker.write_text("| 001 | First | Done | proof |\n| 002 | Second | Open | wait |\n")
            args = ["--tracker", str(tracker), "--record"]
            self.assertEqual(module.main(args), 0)
            state = tracker.with_suffix(".reported.json")
            import json
            self.assertEqual(json.loads(state.read_text())["001"], "Done")
            tracker.write_text("| 001 | First | Open | reopened |\n| 002 | Second | Done | proof |\n")
            self.assertEqual(module.main(args), 0)
            tracker.write_text("| 001 | First | Done | proof |\n| 002 | Second | Done | proof |\n")
            self.assertEqual(module.main(args), 0)
            self.assertEqual(json.loads(state.read_text())["001"], "Done")

    def test_duplicate_ids_rejected(self):
        with TemporaryDirectory() as directory:
            tracker = Path(directory) / "tracker.md"
            tracker.write_text("| 001 | First | Done | x |\n| 001 | Second | Open | y |\n")
            self.assertEqual(module.main(["--tracker", str(tracker)]), 1)


if __name__ == "__main__":
    unittest.main()
