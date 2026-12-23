import importlib.util
from pathlib import Path
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "rishi_workspace", ROOT / "apps" / "workspace" / "workspace.py"
)
rishi_workspace = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(rishi_workspace)


class WorkspaceTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.root = Path(self.tempdir.name)
        self.workspace = rishi_workspace.Workspace(self.root)

    def tearDown(self):
        self.tempdir.cleanup()

    def test_add_and_list_notes(self):
        self.workspace.add_note("My Note", "alpha beta")
        notes = self.workspace.list_notes()
        self.assertEqual(notes[0]["title"], "My Note")
        self.assertEqual(notes[0]["path"], "notes/my-note.md")

    def test_note_overwrite_requires_force(self):
        self.workspace.add_note("My Note", "first")
        with self.assertRaises(ValueError):
            self.workspace.add_note("My Note", "second")
        self.workspace.add_note("My Note", "second", force=True)
        self.assertIn(
            "second",
            (self.root / "notes" / "my-note.md").read_text(encoding="utf-8"),
        )

    def test_vault_index_and_search(self):
        self.workspace.add_note("My Note", "alpha beta")
        indexed = self.workspace.index_vault()
        self.assertGreaterEqual(indexed["count"], 1)
        results = self.workspace.search_vault("beta")["results"]
        self.assertEqual(results[0]["path"], "notes/my-note.md")

    def test_project_scaffolding(self):
        result = self.workspace.init_project("Demo App")
        self.assertEqual(result["path"], "demo-app")
        self.assertTrue((self.root / "demo-app" / "src").is_dir())
        self.assertTrue((self.root / "demo-app" / "tests").is_dir())
        self.assertTrue((self.root / "demo-app" / "README.md").is_file())

    def test_backup_and_restore(self):
        source_root = self.root / "source"
        source_root.mkdir()
        workspace = rishi_workspace.Workspace(source_root)
        workspace.add_note("My Note", "alpha beta")
        (source_root / ".rishi").mkdir()
        (source_root / ".rishi" / "private").write_text("private", encoding="utf-8")
        (source_root / ".git").mkdir()
        (source_root / ".git" / "config").write_text("private", encoding="utf-8")
        outside = self.root / "outside.txt"
        outside.write_text("outside", encoding="utf-8")
        (source_root / "linked.txt").symlink_to(outside)
        backup = self.root / "backup.zip"
        created = rishi_workspace.create_backup(source_root, backup)
        self.assertTrue(created["success"])
        with zipfile.ZipFile(backup) as archive:
            names = archive.namelist()
            self.assertNotIn(".rishi/private", names)
            self.assertNotIn(".git/config", names)
            self.assertNotIn("linked.txt", names)
        restored_root = self.root / "restored"
        restored_root.mkdir()
        restored = rishi_workspace.restore_backup(restored_root, backup)
        self.assertTrue(restored["success"])
        self.assertTrue((restored_root / "notes" / "my-note.md").is_file())

    def test_restore_rejects_unsafe_paths(self):
        backup = self.root / "unsafe.zip"
        with zipfile.ZipFile(backup, "w") as archive:
            archive.writestr("../escape.txt", "bad")
        restored_root = self.root / "restored"
        with self.assertRaises(ValueError):
            rishi_workspace.restore_backup(restored_root, backup)
        self.assertFalse((self.root / "escape.txt").exists())

    def test_slugify_rejects_empty_name(self):
        with self.assertRaises(ValueError):
            rishi_workspace.slugify("---")


if __name__ == "__main__":
    unittest.main()
