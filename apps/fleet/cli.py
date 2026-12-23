#!/usr/bin/env python3
import argparse
import json

from fleet import Fleet, PROFILES


def main():
    parser = argparse.ArgumentParser(description="Rishi fleet prototype.")
    parser.add_argument("--workspace", default=".", help="Workspace root.")
    commands = parser.add_subparsers(dest="command", required=True)

    tenants = commands.add_parser("tenant")
    tenant_commands = tenants.add_subparsers(
        dest="tenant_command", required=True
    )
    tenant_add = tenant_commands.add_parser("add")
    tenant_add.add_argument("name")
    tenant_add.add_argument("--edition", default="community")
    tenant_commands.add_parser("list")

    devices = commands.add_parser("device")
    device_commands = devices.add_subparsers(
        dest="device_command", required=True
    )
    device_add = device_commands.add_parser("add")
    device_add.add_argument("name")
    device_add.add_argument("--profile", choices=PROFILES, default="desktop")
    device_commands.add_parser("list")

    license_parser = commands.add_parser("license")
    license_commands = license_parser.add_subparsers(
        dest="license_command", required=True
    )
    license_check = license_commands.add_parser("check")
    license_check.add_argument("tenant_id")
    license_check.add_argument("feature")

    args = parser.parse_args()
    fleet = Fleet(args.workspace)
    try:
        if args.command == "tenant" and args.tenant_command == "add":
            result = fleet.add_tenant(args.name, args.edition)
        elif args.command == "tenant":
            result = {"success": True, "tenants": fleet.list_tenants()}
        elif args.command == "device" and args.device_command == "add":
            result = fleet.add_device(args.name, args.profile)
        elif args.command == "device":
            result = {"success": True, "devices": fleet.list_devices()}
        else:
            result = fleet.check_entitlement(args.tenant_id, args.feature)
    except (OSError, ValueError, json.JSONDecodeError, KeyError) as error:
        print(json.dumps({"success": False, "error": str(error)}))
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
