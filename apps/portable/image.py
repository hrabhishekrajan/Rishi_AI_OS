import hashlib
import json
from pathlib import Path
import shutil
import subprocess

PROFILES = ("portable", "desktop", "server")


class PortableImage:
    def __init__(self, output):
        self.output = Path(output).resolve()
        self.manifest_path = self.output / "rishi" / "image-manifest.json"

    def write_file(self, relative_path, content):
        path = self.output / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def build_layout(self, profile="portable"):
        if profile not in PROFILES:
            raise ValueError("unsupported profile")
        self.output.mkdir(parents=True, exist_ok=True)
        profile_data = {
            "schema_version": 1,
            "profile": profile,
            "persistence": True,
            "recovery": {"enabled": True, "mode": "metadata_only"},
        }
        self.write_file(
            "rishi/profile.json", json.dumps(profile_data, indent=2) + "\n"
        )
        self.write_file(
            "persistence/rishi.conf",
            "[rishi]\n"
            "persistence = true\n"
            "zram = true\n"
            "zstd = true\n"
            "zswap = auto\n",
        )
        self.write_file(
            "rishi/recovery.json",
            json.dumps(
                {
                    "schema_version": 1,
                    "rollback": "rebuild_from_manifest",
                    "flashing": "not_implemented",
                },
                indent=2,
            )
            + "\n",
        )
        components_path = (
            Path(__file__).resolve().parents[2]
            / "config"
            / "rishi-components.json"
        )
        self.write_file(
            "rishi/components.json", components_path.read_text(encoding="utf-8")
        )
        files = []
        for path in sorted(self.output.rglob("*")):
            if not path.is_file() or path == self.manifest_path:
                continue
            files.append(
                {
                    "path": str(path.relative_to(self.output)),
                    "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                }
            )
        manifest = {
            "schema_version": 1,
            "profile": profile,
            "files": files,
        }
        self.manifest_path.write_text(
            json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
        )
        return {
            "success": True,
            "profile": profile,
            "files": len(files),
            "manifest": str(self.manifest_path.relative_to(self.output)),
        }

    def build_iso(self):
        if not self.manifest_path.exists():
            raise ValueError("build layout first")
        xorriso = shutil.which("xorriso")
        if not xorriso:
            raise RuntimeError("xorriso is required to build an ISO")
        iso_path = self.output.with_suffix(".iso")
        subprocess.run(
            [
                xorriso,
                "-as",
                "mkisofs",
                "-o",
                str(iso_path),
                "-V",
                "RISHI_AI_OS",
                str(self.output),
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        return {"success": True, "iso": str(iso_path)}
