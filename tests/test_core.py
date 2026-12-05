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
