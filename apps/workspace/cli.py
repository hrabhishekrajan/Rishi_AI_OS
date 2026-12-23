#!/usr/bin/env python3
import argparse
import json

from workspace import Workspace, create_backup, restore_backup


def main():
    parser = argparse.ArgumentParser(description="Rishi workspace prototype.")
    parser.add_argument("--workspace", default=".", help="Workspace root.")
    commands = parser.add_subparsers(dest="command", required=True)

    notes = commands.add_parser("notes")
    notes_commands = notes.add_subparsers(dest="notes_command", required=True)
    note_add = notes_commands.add_parser("add")
    note_add.add_argument("title")
    note_add.add_argument("content")
    note_add.add_argument("--force", action="store_true")
    notes_commands.add_parser("list")

    vault = commands.add_parser("vault")
    vault_commands = vault.add_subparsers(dest="vault_command", required=True)
    vault_commands.add_parser("index")
    vault_search = vault_commands.add_parser("search")
    vault_search.add_argument("query")

    project = commands.add_parser("project")
    project_commands = project.add_subparsers(dest="project_command", required=True)
    project_init = project_commands.add_parser("init")
    project_init.add_argument("name")

    backup = commands.add_parser("backup")
    backup_commands = backup.add_subparsers(dest="backup_command", required=True)
    backup_create = backup_commands.add_parser("create")
    backup_create.add_argument("output")
    backup_restore = backup_commands.add_parser("restore")
    backup_restore.add_argument("backup")

    args = parser.parse_args()
    workspace = Workspace(args.workspace)
    try:
        if args.command == "notes" and args.notes_command == "add":
            result = workspace.add_note(
                args.title, args.content, force=args.force
            )
        elif args.command == "notes":
            result = {"success": True, "notes": workspace.list_notes()}
        elif args.command == "vault" and args.vault_command == "index":
            result = workspace.index_vault()
        elif args.command == "vault":
            result = workspace.search_vault(args.query)
        elif args.command == "backup" and args.backup_command == "create":
            result = create_backup(args.workspace, args.output)
        elif args.command == "backup":
            result = restore_backup(args.workspace, args.backup)
        else:
            result = workspace.init_project(args.name)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(json.dumps({"success": False, "error": str(error)}))
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
