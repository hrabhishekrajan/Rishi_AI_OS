import json
from pathlib import Path
import re

PROFILES = ("portable", "desktop", "server")


def slugify(value):
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    if not slug:
        raise ValueError("name must contain letters or numbers")
    return slug


class Fleet:
    def __init__(self, root, config_path=None):
        self.root = Path(root).resolve()
        self.data_dir = self.root / ".rishi" / "fleet"
        self.tenants_dir = self.data_dir / "tenants"
        self.devices_dir = self.data_dir / "devices"
        config_path = (
            Path(config_path)
            if config_path
            else Path(__file__).resolve().parents[2]
            / "config"
            / "rishi-editions.json"
        )
        config = json.loads(config_path.read_text(encoding="utf-8"))
        self.editions = config["editions"]

    def write_record(self, directory, identifier, data, label):
        directory.mkdir(parents=True, exist_ok=True)
        path = directory / f"{identifier}.json"
        if path.exists():
            raise ValueError(f"{label} already exists")
        path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        return data

    def list_records(self, directory):
        if not directory.exists():
            return []
        return [
            json.loads(path.read_text(encoding="utf-8"))
            for path in sorted(directory.glob("*.json"))
        ]

    def add_tenant(self, name, edition="community"):
        if edition not in self.editions:
            raise ValueError("unsupported edition")
        identifier = slugify(name)
        tenant = {
            "id": identifier,
            "name": name,
            "edition": edition,
            "entitlements": sorted(self.editions[edition]["features"]),
        }
        return self.write_record(
            self.tenants_dir, identifier, tenant, "tenant"
        )

    def list_tenants(self):
        return self.list_records(self.tenants_dir)

    def add_device(self, name, profile="desktop"):
        if profile not in PROFILES:
            raise ValueError("unsupported profile")
        identifier = slugify(name)
        device = {
            "id": identifier,
            "name": name,
            "profile": profile,
            "status": "registered",
        }
        return self.write_record(
            self.devices_dir, identifier, device, "device"
        )

    def list_devices(self):
        return self.list_records(self.devices_dir)

    def check_entitlement(self, tenant_id, feature):
        tenant = next(
            (
                item
                for item in self.list_tenants()
                if item["id"] == tenant_id
            ),
            None,
        )
        if tenant is None:
            raise ValueError("tenant not found")
        return {
            "success": True,
            "tenant": tenant_id,
            "feature": feature,
            "allowed": feature in tenant.get("entitlements", []),
        }
