import unittest

from core.module_manager import (
    load_registry,
    list_modules,
    health_report,
    set_enabled,
)


class NovaModuleTests(unittest.TestCase):

    def test_registry_exists(self):
        registry = load_registry()
        self.assertIn("core", registry)
        self.assertIn("terminal", registry)

    def test_module_listing(self):
        modules = list_modules()
        names = [module["name"] for module in modules]

        self.assertIn("core", names)
        self.assertIn("security", names)

    def test_health_states(self):
        report = health_report()
        states = {module["health"] for module in report}

        self.assertTrue(
            states.issubset({
                "READY",
                "SCAFFOLD",
                "DISABLED",
                "MISSING",
            })
        )

    def test_critical_module_protection(self):
        success, message = set_enabled("core", False)

        self.assertFalse(success)
        self.assertIn("critical", message.lower())

    def test_enable_disable(self):
        registry = load_registry()
        original = registry["security"]["enabled"]

        try:
            success, _ = set_enabled("security", False)
            self.assertTrue(success)

            registry = load_registry()
            self.assertFalse(registry["security"]["enabled"])

            success, _ = set_enabled("security", True)
            self.assertTrue(success)

        finally:
            set_enabled("security", original)


if __name__ == "__main__":
    unittest.main()
