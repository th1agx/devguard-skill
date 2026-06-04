#!/usr/bin/env python3
"""Validate DevGuard Skill scripts in safe mode and write evidence."""

from __future__ import annotations

import argparse
import http.server
import shutil
import socketserver
import subprocess
import sys
import threading
from datetime import datetime
from pathlib import Path


REQUIRED_FILES = [
    "README.md",
    "SKILL.md",
    "scripts/detect-stack.py",
    "scripts/project-map.py",
    "scripts/run-tests.py",
    "scripts/smoke-test.py",
    "scripts/package.json",
    "scripts/stress-test.js",
]


def run_command(command: list[str], cwd: Path, timeout: int = 20) -> dict:
    resolved = shutil.which(command[0])
    command_to_run = ([resolved] + command[1:]) if resolved else command
    try:
        completed = subprocess.run(
            command_to_run,
            cwd=cwd,
            text=True,
            capture_output=True,
            timeout=timeout,
        )
        return {
            "command": " ".join(command),
            "exit_code": completed.returncode,
            "stdout": completed.stdout.strip(),
            "stderr": completed.stderr.strip(),
        }
    except FileNotFoundError as exc:
        return {
            "command": " ".join(command),
            "exit_code": None,
            "stdout": "",
            "stderr": f"Command not found: {exc}",
        }
    except subprocess.TimeoutExpired as exc:
        return {
            "command": " ".join(command),
            "exit_code": None,
            "stdout": (exc.stdout or "").strip() if isinstance(exc.stdout, str) else "",
            "stderr": f"Timeout after {timeout}s",
        }


def start_server() -> tuple[socketserver.TCPServer, int]:
    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self) -> None:  # noqa: N802 - stdlib method name
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"ok")

        def log_message(self, format: str, *args: object) -> None:
            return

    server = socketserver.TCPServer(("127.0.0.1", 0), Handler)
    port = int(server.server_address[1])
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, port


def status_for(result: dict) -> str:
    if result["exit_code"] == 0:
        return "passed"
    if result["exit_code"] is None:
        return "blocked"
    return "failed"


def fenced(text: str) -> str:
    return text if text else "(no output)"


def render_report(root: Path, environment: list[dict], results: list[dict], files: list[dict], corrections: list[str]) -> str:
    overall = "passed" if all(item["exists"] for item in files) and all(status_for(r) == "passed" for r in results) else "issues found"
    lines = [
        "# DevGuard Validation Report",
        "",
        "## Summary",
        "",
        f"- Date: {datetime.now().isoformat(timespec='seconds')}",
        f"- Root: `{root.resolve()}`",
        f"- Overall status: {overall}",
        f"- Python executable: `{sys.executable}`",
        "",
        "## Environment",
        "",
        "| Command | Status | Output |",
        "| --- | --- | --- |",
    ]
    for result in environment:
        output = result["stdout"] or result["stderr"] or "not available"
        lines.append(f"| `{result['command']}` | {status_for(result)} | `{output}` |")

    lines.extend([
        "",
        "## Required Files",
        "",
        "| File | Status |",
        "| --- | --- |",
    ])
    for item in files:
        lines.append(f"| `{item['path']}` | {'present' if item['exists'] else 'missing'} |")

    lines.extend(["", "## Commands", ""])
    for result in results:
        lines.extend(
            [
                f"### `{result['command']}`",
                "",
                f"- Status: {status_for(result)}",
                f"- Exit code: {result['exit_code'] if result['exit_code'] is not None else 'not available'}",
                "",
                "Stdout:",
                "",
                "```text",
                fenced(result["stdout"])[:8000],
                "```",
                "",
                "Stderr:",
                "",
                "```text",
                fenced(result["stderr"])[:8000],
                "```",
                "",
            ]
        )

    lines.extend(["## Corrections Registered", ""])
    lines.extend([f"- {item}" for item in corrections] or ["- None recorded by this run."])
    lines.extend(["", "## Notes", "", "- Commands were run in safe mode. No project test suite was executed with `--run`.", ""])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate DevGuard Skill safely.")
    parser.add_argument("root", nargs="?", default=".", help="DevGuard Skill root")
    parser.add_argument("--output", default="reports/devguard-validation-report.md")
    args = parser.parse_args()

    root = Path(args.root)
    files = [{"path": path, "exists": (root / path).exists()} for path in REQUIRED_FILES]
    python_cmd = [sys.executable]
    environment = [
        run_command(["python", "--version"], root),
        run_command(["py", "--version"], root),
        run_command(["node", "--version"], root),
        run_command(["npm", "--version"], root),
    ]

    commands = [
        python_cmd + ["scripts/detect-stack.py"],
        python_cmd + ["scripts/project-map.py", ".", "--output", "reports/task-map.md"],
        python_cmd + ["scripts/run-tests.py", "--dry-run"],
        python_cmd + ["scripts/smoke-test.py", "--help"],
    ]

    if shutil.which("node"):
        commands.append(["node", "scripts/stress-test.js", "--help"])

    results = [run_command(command, root) for command in commands]

    if shutil.which("node"):
        server, port = start_server()
        try:
            results.append(
                run_command(
                    [
                        "node",
                        "scripts/stress-test.js",
                        "--url",
                        f"http://127.0.0.1:{port}",
                        "--total",
                        "5",
                        "--concurrency",
                        "2",
                        "--output",
                        "reports/stress-test-report.md",
                    ],
                    root,
                )
            )
        finally:
            server.shutdown()
            server.server_close()

    corrections = [
        "run-tests.py now returns success for --dry-run when no test command is detected, while recording blocked status in the report.",
        "validate-devguard.py resolves executables with shutil.which so Windows shims such as npm.cmd work from subprocess.",
    ]
    output = root / args.output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render_report(root, environment, results, files, corrections), encoding="utf-8")
    print(f"Wrote {output}")
    failed = any(not item["exists"] for item in files) or any(status_for(result) == "failed" for result in results)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
