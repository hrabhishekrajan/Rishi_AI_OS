#!/usr/bin/env python3
import argparse
import json

from runtime import RishiAgent


def main():
    parser = argparse.ArgumentParser(description="Run the rishi-agent Phase 2 prototype.")
    parser.add_argument("intent", help="Natural-language intent, such as 'list files'.")
    parser.add_argument("--workspace", default=".", help="Workspace root.")
    parser.add_argument(
        "--approve",
        action="store_true",
        help="Approve the planned read-only tools.",
    )
    parser.add_argument("--audit", help="Audit log path.")
    args = parser.parse_args()
    agent = RishiAgent(args.workspace, args.audit)
    result = agent.run(args.intent, approved=args.approve)
    print(json.dumps(result, indent=2))
    if result["status"] == "completed":
        return 0
    if result["status"] == "failed":
        return 1
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
