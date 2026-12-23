import json
from pathlib import Path
import re

MAX_FILE_BYTES = 1024 * 1024
MAX_FILES = 100


class ToolRegistry:
    def __init__(self):
        self._tools = {}

    def register(self, name, handler):
        self._tools[name] = handler

    def get(self, name):
        return self._tools.get(name)

    def names(self):
        return sorted(self._tools)


def resolve_within_workspace(workspace, relative_path):
    root = Path(workspace).resolve()
    candidate = (root / relative_path).resolve()
    if candidate != root and root not in candidate.parents:
        raise ValueError("path escapes workspace")
    return candidate


def list_files(workspace, args):
    root = Path(workspace).resolve()
    target = resolve_within_workspace(root, args.get("path", "."))
    if not target.is_dir():
        return {"success": False, "error": "not a directory"}
    files = []
    for path in target.rglob("*"):
        if not path.is_file():
            continue
        resolved = path.resolve()
        if resolved != root and root not in resolved.parents:
            continue
        files.append(str(path.relative_to(root)))
        if len(files) >= MAX_FILES:
            break
    return {
        "success": True,
        "files": sorted(files),
        "truncated": len(files) >= MAX_FILES,
    }


def read_file(workspace, args):
    root = Path(workspace).resolve()
    relative_path = args.get("path")
    if not relative_path:
        return {"success": False, "error": "path is required"}
    target = resolve_within_workspace(root, relative_path)
    if not target.is_file():
        return {"success": False, "error": "not a file"}
    if target.stat().st_size > MAX_FILE_BYTES:
        return {"success": False, "error": "file exceeds size limit"}
    return {
        "success": True,
        "path": str(target.relative_to(root)),
        "content": target.read_text(encoding="utf-8", errors="replace"),
    }


def write_file(workspace, args):
    root = Path(workspace).resolve()
    relative_path = args.get("path")
    content = args.get("content")
    if not relative_path or content is None:
        return {"success": False, "error": "path and content are required"}
    target = resolve_within_workspace(root, relative_path)
    if target.is_dir():
        return {"success": False, "error": "target is a directory"}
    if len(content.encode("utf-8")) > MAX_FILE_BYTES:
        return {"success": False, "error": "content exceeds size limit"}
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    return {"success": True, "path": str(target.relative_to(root))}


class RishiAgent:
    def __init__(self, workspace, audit_path=None):
        self.workspace = Path(workspace).resolve()
        self.audit_path = (
            Path(audit_path)
            if audit_path
            else self.workspace / ".rishi" / "rishi-agent-audit.jsonl"
        )
        self.registry = ToolRegistry()
        self.registry.register(
            "list_files", lambda args: list_files(self.workspace, args)
        )
        self.registry.register(
            "read_file", lambda args: read_file(self.workspace, args)
        )
        self.registry.register(
            "write_file", lambda args: write_file(self.workspace, args)
        )

    def plan(self, intent):
        text = intent.strip()
        lowered = text.lower()
        match = re.search(r"list files and read\s+(.+)", text, re.IGNORECASE)
        if match:
            path = match.group(1).strip()
            if path:
                return [
                    {"tool": "list_files", "args": {"path": "."}},
                    {"tool": "read_file", "args": {"path": path}},
                ]
        if lowered.startswith("write "):
            parts = text.split(maxsplit=2)
            if len(parts) == 3:
                return [
                    {
                        "tool": "write_file",
                        "args": {"path": parts[1], "content": parts[2]},
                    }
                ]
        if lowered in ("list", "list files", "list directory") or "list files" in lowered:
            return [{"tool": "list_files", "args": {"path": "."}}]
        if lowered.startswith("read "):
            path = text[5:].strip()
            if path:
                return [{"tool": "read_file", "args": {"path": path}}]
        return []

    def run(self, intent, approved=False):
        plan = self.plan(intent)
        result = {"intent": intent, "plan": plan}
        if not plan:
            result["status"] = "needs_clarification"
            self._audit(result)
            return result
        if not approved:
            result["status"] = "awaiting_approval"
            self._audit(result)
            return result
        results = []
        for step in plan:
            handler = self.registry.get(step["tool"])
            if handler is None:
                output = {"success": False, "error": "tool is not registered"}
            else:
                try:
                    output = handler(step.get("args", {}))
                except Exception as error:
                    output = {"success": False, "error": str(error)}
            results.append({"tool": step["tool"], "result": output})
        result["results"] = results
        result["status"] = (
            "completed"
            if all(item["result"].get("success") for item in results)
            else "failed"
        )
        self._audit(result)
        return result

    def _audit(self, result):
        plan = []
        has_write = False
        for step in result["plan"]:
            args = dict(step.get("args", {}))
            if step["tool"] == "write_file":
                has_write = True
                args.pop("content", None)
            plan.append({"tool": step["tool"], "args": args})
        intent = result["intent"]
        if has_write:
            intent = "<redacted write intent>"
        results = [
            {
                "tool": item["tool"],
                "success": item["result"].get("success", False),
                "error": item["result"].get("error"),
            }
            for item in result.get("results", [])
        ]
        record = {
            "intent": intent,
            "status": result["status"],
            "plan": plan,
            "results": results,
        }
        self.audit_path.parent.mkdir(parents=True, exist_ok=True)
        with self.audit_path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(record, sort_keys=True) + "\n")
