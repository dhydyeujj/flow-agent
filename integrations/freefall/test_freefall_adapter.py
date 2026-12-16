import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from freefall_adapter import plan

class AdapterTests(unittest.TestCase):
    def test_dry_run_only(self):
        with TemporaryDirectory() as folder:
            exe = Path(folder) / "freefall"
            exe.touch()
            with patch("freefall_adapter.subprocess.run") as run:
                plan(exe, "inspect demo")
                args, kwargs = run.call_args
                self.assertEqual(args[0], [str(exe.resolve()), "run", "--dry-run",
                    "--provider", "fake:demo", "--decider", "local", "--text", "inspect demo"])
                self.assertFalse(kwargs["shell"])
                self.assertTrue(kwargs["check"])
                self.assertEqual(kwargs["timeout"], 60)

    @patch("freefall_adapter.subprocess.run")
    def test_invalid_inputs_never_execute(self, run):
        for text in ("", " ", "x" * 2001, "a\x00b", None):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    plan(Path("missing"), text)
        for timeout in (0, 121, True, 2.5):
            with self.assertRaises(ValueError):
                plan(Path("missing"), "demo", timeout=timeout)
        run.assert_not_called()

    @patch("freefall_adapter.subprocess.run")
    def test_missing_executable(self, run):
        with TemporaryDirectory() as folder:
            with self.assertRaises(FileNotFoundError):
                plan(Path(folder) / "missing", "demo")
        run.assert_not_called()

if __name__ == "__main__":
    unittest.main()
