import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "rishi_agent_runtime", ROOT / "agents" / "rishi-agent" / "runtime.py"
)
rishi_agent_runtime = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(rishi_agent_runtime)


class RishiAgentRuntimeTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.root = Path(self.tempdir.name)
        self.workspace = self.root / "workspace"
        self.workspace.mkdir()
        (self.workspace / "a.txt").write_text("alpha", encoding="utf-8")
        (self.workspace / "sub").mkdir()
        (self.workspace / "sub" / "b.txt").write_text("beta", encoding="utf-8")
        (self.root / "outside.txt").write_text("outside", encoding="utf-8")
        self.agent = rishi_agent_runtime.RishiAgent(self.workspace)

    def tearDown(self):
        self.tempdir.cleanup()

    def test_execution_requires_approval(self):
        result = self.agent.run("list files")
        self.assertEqual(result["status"], "awaiting_approval")

    def test_list_files_with_approval(self):
        result = self.agent.run("list files", approved=True)
        self.assertEqual(result["status"], "completed")
        files = result["results"][0]["result"]["files"]
        self.assertIn("a.txt", files)
        self.assertIn("sub/b.txt", files)

    def test_read_file_with_approval(self):
        result = self.agent.run("read a.txt", approved=True)
        self.assertEqual(result["status"], "completed")
        self.assertEqual(result["results"][0]["result"]["content"], "alpha")

    def test_path_escape_is_rejected(self):
        result = self.agent.run("read ../outside.txt", approved=True)
        self.assertEqual(result["status"], "failed")
        self.assertIn("escapes workspace", result["results"][0]["result"]["error"])

    def test_unsupported_intent_needs_clarification(self):
        result = self.agent.run("build something")
        self.assertEqual(result["status"], "needs_clarification")

    def test_write_file_with_approval(self):
        result = self.agent.run("write note.txt hello", approved=True)
        self.assertEqual(result["status"], "completed")
        self.assertEqual(
            (self.workspace / "note.txt").read_text(encoding="utf-8"), "hello"
        )

    def test_write_file_requires_approval(self):
        result = self.agent.run("write note.txt hello")
        self.assertEqual(result["status"], "awaiting_approval")

    def test_multi_step_plan(self):
        result = self.agent.run("LIST FILES AND READ a.txt", approved=True)
        self.assertEqual(result["status"], "completed")
        self.assertEqual(len(result["results"]), 2)
        self.assertEqual(result["results"][1]["result"]["content"], "alpha")

    def test_audit_excludes_file_content(self):
        self.agent.run("read a.txt", approved=True)
        audit = self.agent.audit_path.read_text(encoding="utf-8")
        self.assertNotIn("alpha", audit)
        self.assertIn("read_file", audit)

    def test_audit_excludes_write_content(self):
        self.agent.run("write note.txt super-secret", approved=True)
        audit = self.agent.audit_path.read_text(encoding="utf-8")
        self.assertNotIn("super-secret", audit)
        self.assertIn("write_file", audit)
        self.assertIn("note.txt", audit)


if __name__ == "__main__":
    unittest.main()
