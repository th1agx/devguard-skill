#!/usr/bin/env python3
"""Detect common software stacks for DevGuard."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def exists(root: Path, *names: str) -> bool:
    return any((root / name).exists() for name in names)


def detect(root: Path) -> dict:
    package_json = root / "package.json"
    composer_json = root / "composer.json"
    pyproject = root / "pyproject.toml"

    data = {
        "root": str(root.resolve()),
        "languages": [],
        "frameworks": [],
        "package_managers": [],
        "test_frameworks": [],
        "frontend": [],
        "databases_or_migrations": [],
        "config_files": [],
    }

    if exists(root, "pyproject.toml", "requirements.txt", "setup.py", "setup.cfg"):
        data["languages"].append("Python")
        if exists(root, "requirements.txt"):
            data["package_managers"].append("pip")
        if "poetry" in read_text(pyproject).lower():
            data["package_managers"].append("poetry")
        if exists(root, "uv.lock"):
            data["package_managers"].append("uv")
        if "pytest" in read_text(pyproject).lower() or exists(root, "pytest.ini"):
            data["test_frameworks"].append("pytest")

    if package_json.exists():
        data["languages"].append("JavaScript/TypeScript")
        pkg = read_text(package_json).lower()
        if exists(root, "pnpm-lock.yaml"):
            data["package_managers"].append("pnpm")
        elif exists(root, "yarn.lock"):
            data["package_managers"].append("yarn")
        else:
            data["package_managers"].append("npm")
        for name in ("vitest", "jest", "mocha", "playwright", "cypress"):
            if name in pkg:
                data["test_frameworks"].append(name)
        if "node --test" in pkg:
            data["test_frameworks"].append("node:test")
        for name in ("vite", "next", "react", "vue", "svelte", "nuxt"):
            if name in pkg:
                data["frontend"].append(name)

    if composer_json.exists() or exists(root, "artisan"):
        data["languages"].append("PHP")
        data["package_managers"].append("composer")
        composer = read_text(composer_json).lower()
        if "laravel/framework" in composer or exists(root, "artisan"):
            data["frameworks"].append("Laravel")
        if "pestphp/pest" in composer:
            data["test_frameworks"].append("pest")
        if "phpunit" in composer or exists(root, "phpunit.xml", "phpunit.xml.dist"):
            data["test_frameworks"].append("phpunit")

    if exists(root, "pom.xml", "build.gradle", "build.gradle.kts"):
        data["languages"].append("Java")
        if exists(root, "pom.xml"):
            data["package_managers"].append("maven")
        if exists(root, "build.gradle", "build.gradle.kts"):
            data["package_managers"].append("gradle")

    migration_markers = [
        "database/migrations",
        "migrations",
        "prisma",
        "alembic",
        "db/migrate",
    ]
    for marker in migration_markers:
        if (root / marker).exists():
            data["databases_or_migrations"].append(marker)

    config_names = [
        "package.json",
        "composer.json",
        "pyproject.toml",
        "requirements.txt",
        "pom.xml",
        "build.gradle",
        "vite.config.js",
        "next.config.js",
        ".env.example",
    ]
    data["config_files"] = [name for name in config_names if (root / name).exists()]

    for key in ("languages", "frameworks", "package_managers", "test_frameworks", "frontend", "databases_or_migrations"):
        data[key] = sorted(set(data[key]))
    return data


def main() -> int:
    parser = argparse.ArgumentParser(description="Detect project stack for DevGuard.")
    parser.add_argument("root", nargs="?", default=".", help="Project root")
    parser.add_argument("--json", action="store_true", help="Print JSON")
    args = parser.parse_args()

    result = detect(Path(args.root))
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for key, value in result.items():
            print(f"{key}: {', '.join(value) if isinstance(value, list) else value}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
