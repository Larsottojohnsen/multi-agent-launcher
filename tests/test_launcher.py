import importlib.machinery
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch


SOURCE = Path(__file__).resolve().parents[1] / "launcher.pyw"
loader = importlib.machinery.SourceFileLoader("trio_launcher", str(SOURCE))
spec = importlib.util.spec_from_loader(loader.name, loader)
launcher = importlib.util.module_from_spec(spec)
loader.exec_module(launcher)


class LauncherTests(unittest.TestCase):
    def test_launches_any_configured_count_in_order(self):
        for count in (1, 3, 5, 10):
            with self.subTest(count=count):
                engine = Mock()
                engine.valid_profile_name.return_value = True
                names = [f"Profile {number}" for number in range(1, count + 1)]
                with patch.object(launcher.time, "sleep"):
                    failures = launcher.launch_profiles(engine, names)
                self.assertEqual(failures, [])
                self.assertEqual([call.args[0] for call in engine.launch_profile.call_args_list], names)
                engine.set_app.assert_called_once_with(engine.CODEX, persist=False)
                engine.launch_account.assert_not_called()
                engine.close_profile.assert_not_called()

    def test_reads_one_three_and_five_profile_configs(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "engine.py").touch()
            for count in (1, 3, 5):
                with self.subTest(count=count):
                    config = {"manager_path": str(root), "profiles": [f"Profile {i}" for i in range(count)]}
                    path = root / "config.json"
                    path.write_text(json.dumps(config), encoding="utf-8")
                    self.assertEqual(launcher.read_config(path), config)

    def test_attempts_remaining_profiles_after_a_launch_failure(self):
        engine = Mock()
        engine.valid_profile_name.return_value = True
        engine.launch_profile.side_effect = [OSError("Test failure"), None, None]
        with patch.object(launcher.time, "sleep"):
            failures = launcher.launch_profiles(engine, ["One", "Two", "Three"])
        self.assertEqual(engine.launch_profile.call_count, 3)
        self.assertEqual(len(failures), 1)
        self.assertIn("One", failures[0])

    def test_invalid_profile_does_not_prevent_other_launches(self):
        engine = Mock()
        engine.valid_profile_name.side_effect = [False, True, True]
        with patch.object(launcher.time, "sleep"):
            failures = launcher.launch_profiles(engine, ["Invalid/", "Two", "Three"])
        self.assertEqual(engine.launch_profile.call_count, 2)
        self.assertEqual(len(failures), 1)

    def test_reads_config_with_spaces_and_unicode(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "engine.py").touch()
            config = {"manager_path": str(root), "profiles": ["Company A", "Company B", "Other Ø"]}
            path = root / "config.json"
            path.write_text(json.dumps(config), encoding="utf-8")
            self.assertEqual(launcher.read_config(path), config)

    def test_rejects_case_insensitive_duplicates(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "config.json"
            path.write_text(json.dumps({"profiles": ["Company", "company", "Three"]}), encoding="utf-8")
            with self.assertRaises(ValueError):
                launcher.read_config(path)

    def test_rejects_missing_manager(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "config.json"
            path.write_text(json.dumps({"manager_path": temporary, "profiles": ["One", "Two", "Three"]}), encoding="utf-8")
            with self.assertRaises(ValueError):
                launcher.read_config(path)


if __name__ == "__main__":
    unittest.main()
