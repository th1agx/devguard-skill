#!/usr/bin/env python3
"""Suggest or run project tests and write a DevGuard report."""

from __future__ import annotations

import argparse
import importlib.util
import subprocess
from datetime import datetime
from pathlib import Path


def load_project_map():
    script = Path(__file__).with_name("project-map.py")
    spec = importlib.util.spec_from_file_location("project_map", script)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


def choose_command(root: Path, explicit: str | None) -> str | None:
    if explicit:
        return explicit
    project_map = load_project_map()
    stack = project_map.load_detect_stack()(root)
    commands = project_map.possible_test_commands(root, stack)
    return commands[0] if commands else None


def write_report(path: Path, status: str, command: str | None, exit_code: int | None, output: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    report = [
        "# Unit Test Report",
        "",
        "## Summary",
        "",
        f"- Status: {status}",
        f"- Date: {datetime.now().isoformat(timespec='seconds')}",
        f"- Command: `{command}`" if command else "- Command: not detected",
        f"- Exit code: {exit_code}" if exit_code is not None else "- Exit code: not run",
        "",
        "## Output Summary",
        "",
        "```text",
        output.strip()[:12000] if output.strip() else "No output.",
        "```",
        "",
    ]
    path.write_text("\n".join(report), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Suggest or run tests for DevGuard.")
    parser.add_argument("root", nargs="?", default=".")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--dry-run", action="store_true")
    mode.add_argument("--run", action="store_true")
    parser.add_argument("--command", help="Explicit test command")
    parser.add_argument("--output", default="reports/unit-test-report.md")
    args = parser.parse_args()

    root = Path(args.root)
    command = choose_command(root, args.command)
    output_path = Path(args.output)

    if not command:
        write_report(output_path, "blocked", None, None, "No test command detected.")
        print("No test command detected.")
        return 0 if args.dry_run else 2

    if args.dry_run:
        message = f"Suggested test command: {command}"
        write_report(output_path, "not run", command, None, message)
        print(message)
        return 0

    completed = subprocess.run(command, cwd=root, shell=True, text=True, capture_output=True)
    combined = (completed.stdout or "") + ("\n" + completed.stderr if completed.stderr else "")
    status = "passed" if completed.returncode == 0 else "failed"
    write_report(output_path, status, command, completed.returncode, combined)
    print(f"{status}: {command}")
    return completed.returncode


if __name__ == "__main__":
    raise SystemExit(main())
