import hashlib
import json
from pathlib import Path
import re
import zipfile

SKIP_DIRECTORIES = {
    ".git",
    ".rishi",
    ".venv",
    "node_modules",
    "__pycache__",
    "dist",
    "build",
    "output",
}


def slugify(value):
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    if not slug:
        raise ValueError("name must contain letters or numbers")
    return slug


class Workspace:
    def __init__(self, root):
        self.root = Path(root).resolve()
        self.notes_dir = self.root / "notes"
        self.data_dir = self.root / ".rishi" / "workspace"
        self.index_path = self.data_dir / "vault-index.json"

    def add_note(self, title, content, force=False):
        self.notes_dir.mkdir(parents=True, exist_ok=True)
        path = self.notes_dir / f"{slugify(title)}.md"
        if path.exists() and not force:
            raise ValueError("note already exists")
        path.write_text(f"# {title}\n\n{content}\n", encoding="utf-8")
        return {
            "success": True,
            "title": title,
            "path": str(path.relative_to(self.root)),
        }

    def list_notes(self):
        if not self.notes_dir.exists():
            return []
        notes = []
        for path in sorted(self.notes_dir.glob("*.md")):
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
            title = lines[0].lstrip("# ").strip() if lines else path.stem
            notes.append(
                {
                    "title": title,
                    "path": str(path.relative_to(self.root)),
                }
            )
        return notes

    def documents(self):
        documents = []
        for path in self.root.rglob("*"):
            if not path.is_file():
                continue
            relative = path.relative_to(self.root)
            if any(part in SKIP_DIRECTORIES for part in relative.parts):
                continue
            if path.suffix.lower() not in (".md", ".txt"):
                continue
            resolved = path.resolve()
            if resolved != self.root and self.root not in resolved.parents:
                continue
            documents.append(path)
        return sorted(documents)

    def index_vault(self):
        documents = []
        for path in self.documents():
            data = path.read_bytes()
            documents.append(
                {
                    "path": str(path.relative_to(self.root)),
                    "sha256": hashlib.sha256(data).hexdigest(),
                    "size_bytes": len(data),
                }
            )
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.index_path.write_text(
            json.dumps({"documents": documents}, indent=2) + "\n",
            encoding="utf-8",
        )
        return {
            "success": True,
            "count": len(documents),
            "index": str(self.index_path.relative_to(self.root)),
        }

    def search_vault(self, query):
        if not self.index_path.exists():
            self.index_vault()
        index = json.loads(self.index_path.read_text(encoding="utf-8"))
        needle = query.casefold()
        results = []
        for document in index.get("documents", []):
            path = self.root / document["path"]
            try:
                lines = path.read_text(
                    encoding="utf-8", errors="replace"
                ).splitlines()
            except OSError:
                continue
            for number, line in enumerate(lines, 1):
                if needle in line.casefold():
                    results.append(
                        {
                            "path": document["path"],
                            "line": number,
                            "text": line.strip(),
                        }
                    )
                    break
        return {"success": True, "query": query, "results": results}

    def init_project(self, name):
        project_name = slugify(name)
        target = self.root / project_name
        if target.exists():
            raise ValueError("project already exists")
        (target / "src").mkdir(parents=True)
        (target / "tests").mkdir()
        (target / "docs").mkdir()
        (target / "README.md").write_text(
            f"# {project_name}\n", encoding="utf-8"
        )
        (target / ".gitignore").write_text(
            "__pycache__/\n*.pyc\n", encoding="utf-8"
        )
        return {"success": True, "path": str(target.relative_to(self.root))}


def create_backup(workspace, output):
    root = Path(workspace).resolve()
    output = Path(output).resolve()
    if output == root or root in output.parents:
        raise ValueError("backup must be outside the workspace")
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(root.rglob("*")):
            if not path.is_file():
                continue
            relative = path.relative_to(root)
            if any(part in SKIP_DIRECTORIES for part in relative.parts):
                continue
            resolved = path.resolve()
            if resolved != root and root not in resolved.parents:
                continue
            archive.write(path, relative)
    return {"success": True, "backup": str(output)}


def restore_backup(workspace, backup):
    root = Path(workspace).resolve()
    root.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(backup) as archive:
        for info in archive.infolist():
            if info.is_dir():
                continue
            target = (root / info.filename).resolve()
            if target != root and root not in target.parents:
                raise ValueError("unsafe backup path")
        archive.extractall(root)
        return {"success": True, "restored": len(archive.infolist())}
