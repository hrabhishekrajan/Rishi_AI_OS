import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "rishi_portable_image", ROOT / "apps" / "portable" / "image.py"
)
portable_image = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(portable_image)


class PortableImageTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.root = Path(self.tempdir.name)

    def tearDown(self):
        self.tempdir.cleanup()

    def test_build_layout(self):
        image = portable_image.PortableImage(self.root / "image")
        result = image.build_layout()
        self.assertTrue(result["success"])
        self.assertTrue(image.manifest_path.is_file())
        persistence = (self.root / "image" / "persistence" / "rishi.conf").read_text(
            encoding="utf-8"
        )
        self.assertIn("zram = true", persistence)
        self.assertIn("zstd = true", persistence)

    def test_layout_is_reproducible(self):
        first = portable_image.PortableImage(self.root / "first")
        second = portable_image.PortableImage(self.root / "second")
        first.build_layout()
        second.build_layout()
        self.assertEqual(
            first.manifest_path.read_text(encoding="utf-8"),
            second.manifest_path.read_text(encoding="utf-8"),
        )

    def test_iso_requires_layout(self):
        image = portable_image.PortableImage(self.root / "image")
        with self.assertRaises(ValueError):
            image.build_iso()

    def test_iso_requires_xorriso(self):
        image = portable_image.PortableImage(self.root / "image")
        image.build_layout()
        with mock.patch.object(portable_image.shutil, "which", return_value=None):
            with self.assertRaises(RuntimeError):
                image.build_iso()


if __name__ == "__main__":
    unittest.main()
