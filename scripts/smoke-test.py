#!/usr/bin/env python3
"""Run simple HTTP smoke checks from a JSON config."""

from __future__ import annotations

import argparse
import json
import time
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path


def request(check: dict, timeout: float) -> dict:
    url = check["url"]
    method = check.get("method", "GET").upper()
    headers = check.get("headers", {})
    body = check.get("body")
    data = body.encode("utf-8") if isinstance(body, str) else None
    req = urllib.request.Request(url, data=data, method=method, headers=headers)
    start = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as response:
            text = response.read(5000).decode("utf-8", errors="ignore")
            elapsed = (time.perf_counter() - start) * 1000
            expected = check.get("expected_status", 200)
            ok = response.status == expected
            contains = check.get("contains")
            if contains:
                ok = ok and contains in text
            return {"status": "passed" if ok else "failed", "code": response.status, "ms": elapsed, "error": ""}
    except urllib.error.HTTPError as exc:
        elapsed = (time.perf_counter() - start) * 1000
        expected = check.get("expected_status", 200)
        status = "passed" if exc.code == expected else "failed"
        return {"status": status, "code": exc.code, "ms": elapsed, "error": str(exc)}
    except Exception as exc:
        elapsed = (time.perf_counter() - start) * 1000
        return {"status": "failed", "code": None, "ms": elapsed, "error": str(exc)}


def render(results: list[tuple[dict, dict]]) -> str:
    lines = [
        "# Smoke Test Report",
        "",
        "## Summary",
        "",
        f"- Status: {'passed' if all(r['status'] == 'passed' for _, r in results) else 'failed'}",
        f"- Date: {datetime.now().isoformat(timespec='seconds')}",
        "",
        "## Checks",
        "",
        "| Check | Target | Status | Evidence |",
        "| --- | --- | --- | --- |",
    ]
    for check, result in results:
        name = check.get("name", check["url"])
        evidence = f"HTTP {result['code']}, {result['ms']:.1f} ms"
        if result["error"]:
            evidence += f", {result['error']}"
        lines.append(f"| {name} | {check['url']} | {result['status']} | {evidence} |")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Run DevGuard HTTP smoke checks.")
    parser.add_argument("config", help="JSON config with a checks array")
    parser.add_argument("--output", default="reports/smoke-test-report.md")
    parser.add_argument("--timeout", type=float, default=5.0)
    args = parser.parse_args()

    config = json.loads(Path(args.config).read_text(encoding="utf-8"))
    checks = config.get("checks", [])
    if not checks:
        raise SystemExit("No checks found in config.")
    results = [(check, request(check, args.timeout)) for check in checks]
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render(results), encoding="utf-8")
    print(f"Wrote {output}")
    return 0 if all(result["status"] == "passed" for _, result in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())

