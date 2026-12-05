import unittest
from core.engine import (
    load_config,
    system_info,
    get_modules,
    git_info
)

class NovaTests(unittest.TestCase):

    def test_configuration(self):
        config = load_config()
        self.assertEqual(config["name"], "NOVA")

    def test_system_information(self):
        info = system_info()
        self.assertIn("python", info)
        self.assertIn("platform", info)

    def test_modules(self):
        modules = get_modules()
        self.assertIn("core", modules)
        self.assertIn("terminal", modules)

    def test_git_information(self):
        info = git_info()
        self.assertIn("initialized", info)

if __name__ == "__main__":
    unittest.main()

class NovaMonitorTests(unittest.TestCase):

    def test_monitor_snapshot(self):
        from core.monitor import snapshot

        data = snapshot()

        self.assertIn("memory", data)
        self.assertIn("storage", data)
        self.assertIn("cpu", data)

    def test_storage(self):
        from core.monitor import storage_info

        data = storage_info()

        self.assertGreater(data["total"], 0)
        self.assertGreaterEqual(data["percent"], 0)

    def test_github_module(self):
        from core.github import status

        data = status()

        self.assertIn("success", data)
