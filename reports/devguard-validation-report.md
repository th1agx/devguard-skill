# DevGuard Validation Report

## Summary

- Date: 2026-06-04T15:56:13
- Root: `D:\Programação\DevGuard Skill`
- Overall status: passed
- Python executable: `C:\Python312\python.exe`

## Environment

| Command | Status | Output |
| --- | --- | --- |
| `python --version` | passed | `Python 3.12.10` |
| `py --version` | passed | `Python 3.12.10` |
| `node --version` | passed | `v20.17.0` |
| `npm --version` | passed | `10.8.2` |

## Required Files

| File | Status |
| --- | --- |
| `README.md` | present |
| `SKILL.md` | present |
| `scripts/detect-stack.py` | present |
| `scripts/project-map.py` | present |
| `scripts/run-tests.py` | present |
| `scripts/smoke-test.py` | present |
| `scripts/package.json` | present |
| `scripts/stress-test.js` | present |

## Commands

### `C:\Python312\python.exe scripts/detect-stack.py`

- Status: passed
- Exit code: 0

Stdout:

```text
root: D:\Programação\DevGuard Skill
languages: 
frameworks: 
package_managers: 
test_frameworks: 
frontend: 
databases_or_migrations: 
config_files:
```

Stderr:

```text
(no output)
```

### `C:\Python312\python.exe scripts/project-map.py . --output reports/task-map.md`

- Status: passed
- Exit code: 0

Stdout:

```text
Wrote reports\task-map.md
```

Stderr:

```text
(no output)
```

### `C:\Python312\python.exe scripts/run-tests.py --dry-run`

- Status: passed
- Exit code: 0

Stdout:

```text
No test command detected.
```

Stderr:

```text
(no output)
```

### `C:\Python312\python.exe scripts/smoke-test.py --help`

- Status: passed
- Exit code: 0

Stdout:

```text
usage: smoke-test.py [-h] [--output OUTPUT] [--timeout TIMEOUT] config

Run DevGuard HTTP smoke checks.

positional arguments:
  config             JSON config with a checks array

options:
  -h, --help         show this help message and exit
  --output OUTPUT
  --timeout TIMEOUT
```

Stderr:

```text
(no output)
```

### `node scripts/stress-test.js --help`

- Status: passed
- Exit code: 0

Stdout:

```text
Usage: node scripts/stress-test.js --url <url> [--total 100] [--concurrency 10] [--timeout 5000] [--output reports/stress-test-report.md]
```

Stderr:

```text
(no output)
```

### `node scripts/stress-test.js --url http://127.0.0.1:58221 --total 5 --concurrency 2 --output reports/stress-test-report.md`

- Status: passed
- Exit code: 0

Stdout:

```text
Wrote reports/stress-test-report.md
```

Stderr:

```text
(no output)
```

## Corrections Registered

- run-tests.py now returns success for --dry-run when no test command is detected, while recording blocked status in the report.
- validate-devguard.py resolves executables with shutil.which so Windows shims such as npm.cmd work from subprocess.

## Notes

- Commands were run in safe mode. No project test suite was executed with `--run`.
