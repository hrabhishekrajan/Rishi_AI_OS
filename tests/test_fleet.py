import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "rishi_fleet", ROOT / "apps" / "fleet" / "fleet.py"
)
rishi_fleet = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(rishi_fleet)


class FleetTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.root = Path(self.tempdir.name)
        self.fleet = rishi_fleet.Fleet(self.root)

    def tearDown(self):
        self.tempdir.cleanup()

    def test_add_and_list_tenant(self):
        tenant = self.fleet.add_tenant("Acme", edition="community")
        self.assertEqual(tenant["id"], "acme")
        self.assertEqual(len(self.fleet.list_tenants()), 1)

    def test_duplicate_tenant_is_rejected(self):
        self.fleet.add_tenant("Acme")
        with self.assertRaises(ValueError):
            self.fleet.add_tenant("Acme")

    def test_add_and_list_device(self):
        device = self.fleet.add_device("Laptop One", profile="desktop")
        self.assertEqual(device["id"], "laptop-one")
        self.assertEqual(len(self.fleet.list_devices()), 1)

    def test_entitlement_policy(self):
        self.fleet.add_tenant("Acme", edition="community")
        allowed = self.fleet.check_entitlement("acme", "local-models")
        denied = self.fleet.check_entitlement("acme", "fleet-management")
        self.assertTrue(allowed["allowed"])
        self.assertFalse(denied["allowed"])

    def test_commercial_entitlement(self):
        self.fleet.add_tenant("Acme", edition="commercial")
        result = self.fleet.check_entitlement("acme", "fleet-management")
        self.assertTrue(result["allowed"])


if __name__ == "__main__":
    unittest.main()
