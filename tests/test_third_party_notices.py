from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ThirdPartyNoticeTests(unittest.TestCase):
    def test_required_license_files_exist(self):
        required = [
            "LICENSE",
            "NOTICE",
            "THIRD_PARTY_NOTICES.md",
            "docs/LICENSING.md",
            "vendor/zx/LICENSE",
            "vendor/zx/build/3rd-party-licenses",
            "vendor/icode-dive/LICENSE",
            "vendor/icode-dive/THIRD_PARTY_NOTICES.md",
            "vendor/smolagents/LICENSE",
            "vendor/nanoagent/LICENSE.copying",
        ]
        for relative in required:
            with self.subTest(path=relative):
                self.assertTrue((ROOT / relative).is_file(), relative)

    def test_rishi_original_license_is_apache(self):
        license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertIn("Apache License", license_text)
        self.assertIn("Copyright (c) 2026 hrabhishekrajan", license_text)
        notice = (ROOT / "NOTICE").read_text(encoding="utf-8")
        self.assertIn("does not relicense upstream code", notice)

    def test_notice_index_covers_vendored_components(self):
        notices = (ROOT / "THIRD_PARTY_NOTICES.md").read_text(encoding="utf-8")
        for component in ("zx", "icode-dive", "smolagents", "nanoagent"):
            with self.subTest(component=component):
                self.assertIn(component, notices)


if __name__ == "__main__":
    unittest.main()
