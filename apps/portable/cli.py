#!/usr/bin/env python3
import argparse
import json
import subprocess

from image import PortableImage, PROFILES


def main():
    parser = argparse.ArgumentParser(description="Rishi portable image prototype.")
    commands = parser.add_subparsers(dest="command", required=True)

    layout = commands.add_parser("layout")
    layout.add_argument("--output", required=True)
    layout.add_argument("--profile", choices=PROFILES, default="portable")

    iso = commands.add_parser("iso")
    iso.add_argument("--output", required=True)

    args = parser.parse_args()
    image = PortableImage(args.output)
    try:
        if args.command == "layout":
            result = image.build_layout(args.profile)
        else:
            result = image.build_iso()
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as error:
        print(json.dumps({"success": False, "error": str(error)}))
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
