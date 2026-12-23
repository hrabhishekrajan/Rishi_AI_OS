import importlib.util
from pathlib import Path
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "rishi_detect", ROOT / "scripts" / "rishi_detect.py"
)
rishi_detect = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(rishi_detect)


class RishiDetectTests(unittest.TestCase):
    def test_parse_os_release(self):
        values = rishi_detect.parse_os_release(
            'ID="debian"\nVERSION_ID="12"\nPRETTY_NAME="Debian GNU/Linux 12 (bookworm)"\n'
        )
        self.assertEqual(values["ID"], "debian")
        self.assertEqual(values["VERSION_ID"], "12")
        self.assertEqual(values["PRETTY_NAME"], "Debian GNU/Linux 12 (bookworm)")

    def test_select_profile_explicit(self):
        host = {
            "virtualization": "kvm",
            "display": True,
            "memory": {"total_mib": 8192},
        }
        self.assertEqual(rishi_detect.select_profile("portable", host), "portable")

    def test_select_profile_auto(self):
        host = {
            "virtualization": "kvm",
            "display": True,
            "memory": {"total_mib": 8192},
        }
        self.assertEqual(rishi_detect.select_profile("auto", host), "server")
        host["virtualization"] = "none"
        self.assertEqual(rishi_detect.select_profile("auto", host), "desktop")
        host["display"] = False
        host["memory"]["total_mib"] = 1024
        self.assertEqual(rishi_detect.select_profile("auto", host), "portable")

    def test_detect_component(self):
        component = {
            "id": "bun",
            "name": "Bun",
            "category": "runtime",
            "commands": ["bun"],
            "modules": [],
            "profiles": ["desktop"],
        }
        with mock.patch.object(
            rishi_detect.shutil, "which", return_value="/usr/bin/bun"
        ):
            detected = rishi_detect.detect_component(component, {})
        self.assertEqual(detected["state"], "present")
        self.assertEqual(detected["detections"], ["command:bun"])

    def test_build_manifest_recommendation(self):
        catalog = {
            "components": [
                {
                    "id": "bun",
                    "name": "Bun",
                    "category": "runtime",
                    "commands": ["bun"],
                    "modules": [],
                    "profiles": ["desktop"],
                }
            ]
        }
        manifest = rishi_detect.build_manifest(
            catalog, "desktop", {"kernel_features": {}}, "explicit"
        )
        self.assertTrue(manifest["components"][0]["recommended_for_profile"])
        self.assertFalse(manifest["installation"]["auto_install"])

    def test_driver_hints(self):
        host = {
            "gpus": ["0000:01:00.0 VGA compatible controller: NVIDIA Corporation"],
            "virtualization": "none",
            "memory": {"zram_devices": ["zram0"]},
            "network_interfaces": ["eth0"],
        }
        hints = rishi_detect.detect_driver_hints(host)
        identifiers = {hint["id"] for hint in hints}
        self.assertIn("nvidia-driver", identifiers)
        self.assertIn("gpu-driver", identifiers)
        self.assertIn("zram", identifiers)
        self.assertIn("network-firmware", identifiers)
        self.assertNotIn("kvm", identifiers)

    def test_base_os_selection(self):
        self.assertEqual(
            rishi_detect.select_base_os("portable", {"memory": {"total_mib": 1024}}),
            "alpine",
        )
        self.assertEqual(
            rishi_detect.select_base_os("desktop", {"memory": {"total_mib": 8192}}),
            "debian",
        )

    def test_model_requirements(self):
        host = {
            "gpus": ["VGA compatible controller: NVIDIA Corporation"],
            "memory": {"total_mib": 4096},
            "architecture": "x86_64",
        }
        requirements = rishi_detect.detect_model_requirements(host)
        identifiers = {requirement["id"] for requirement in requirements}
        self.assertIn("local-model", identifiers)
        self.assertIn("nvidia-acceleration", identifiers)
        self.assertIn("slm", identifiers)
        self.assertNotIn("arm64-build", identifiers)


if __name__ == "__main__":
    unittest.main()
