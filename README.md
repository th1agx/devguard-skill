# DevGuard Skill

A cross-agent development discipline skill for SDD, planning, testing, smoke checks, stress checks and evidence-based delivery.

DevGuard Skill is a practical workflow for AI coding agents. It helps Claude Code, Codex, Cursor, Gemini CLI, Copilot CLI, OpenCode and similar tools work with a repeatable development discipline instead of jumping from prompt to patch.

## Problem It Solves

AI agents often move too fast: they infer architecture from fragments, skip tests, over-edit unrelated files and report confidence without evidence. DevGuard adds a lightweight operating path:

1. Map the project.
2. Write a spec.
3. Plan a small implementation.
4. Implement the smallest useful slice.
5. Run unit tests when available.
6. Run smoke checks where meaningful.
7. Run basic stress checks when appropriate.
8. Review the diff and deliver evidence.

## What Is Included

- `SKILL.md`: main agent instructions.
- `prompts/`: reusable prompts for planning, implementation, testing, review and evidence.
- `templates/`: fillable Markdown artifacts for specs, plans and reports.
- `scripts/`: Python and Node utilities for stack detection, project mapping, tests, smoke checks and stress checks.
- `docs/`: installation, workflow, command and compatibility guidance.
- `examples/`: Laravel, Node and Python adaptation notes.

## Install In A Project

Copy this repository into a project or into a reusable agent skills directory.

Project-local install:

```bash
git clone <your-devguard-skill-repo-url> devguard-skill
```

Manual copy:

```bash
cp -R devguard-skill /path/to/your/project/devguard-skill
```

Codex skill install:

```bash
mkdir -p ~/.codex/skills
cp -R devguard-skill ~/.codex/skills/devguard-skill
```

Claude Code or Cursor project context:

```bash
cp -R devguard-skill .devguard
```

Then ask the agent to read `.devguard/SKILL.md` or `devguard-skill/SKILL.md`.

## Use With Claude Code

Example prompt:

```text
Use DevGuard Skill from .devguard/SKILL.md. First map this project, then create a spec and implementation plan before changing code. Do not claim tests passed without command output.
Task: add password reset request rate limiting.
```

## Use With Codex

Example prompt:

```text
Use the DevGuard Skill in ./devguard-skill. Follow its map -> spec -> plan -> implement -> test -> review workflow. Implement only the smallest safe slice.
Task: fix the API validation bug described below...
```

## Use With Cursor

Example prompt:

```text
Apply DevGuard Skill. Use ./devguard-skill/SKILL.md as the working method. Produce a spec, plan and final evidence report. Keep changes scoped.
Task: refactor the invoice calculation tests to cover discounts.
```

## Generic LLM Use

Paste `SKILL.md` or reference it as project context. Ask the agent to use the command-style workflows:

- `/map-project`
- `/spec-task`
- `/plan-task`
- `/implement-slice`
- `/run-unit-tests`
- `/run-smoke-tests`
- `/run-stress-test`
- `/review-changes`
- `/final-report`

## Script Examples

Detect stack:

```bash
python devguard-skill/scripts/detect-stack.py .
```

Create a project map:

```bash
python devguard-skill/scripts/project-map.py . --output reports/task-map.md
```

Suggest tests without running them:

```bash
python devguard-skill/scripts/run-tests.py . --dry-run
```

Run detected tests and save a report:

```bash
python devguard-skill/scripts/run-tests.py . --run
```

Run smoke checks from a JSON config:

```bash
python devguard-skill/scripts/smoke-test.py smoke.json --output reports/smoke-test-report.md
```

Run a basic stress check:

```bash
node devguard-skill/scripts/stress-test.js --url http://localhost:3000 --total 100 --concurrency 10 --timeout 5000
```

Validate DevGuard itself:

```bash
python devguard-skill/scripts/validate-devguard.py devguard-skill
```

## Validation Status

Validated on 2026-06-04 in `D:\Programação\DevGuard Skill`.

Environment:

- `python --version`: Python 3.12.10
- `py --version`: Python 3.12.10
- `node --version`: v20.17.0
- `npm --version`: 10.8.2

Scripts tested:

- `python scripts/detect-stack.py`: passed.
- `python scripts/project-map.py`: passed and generated `reports/task-map.md`.
- `python scripts/run-tests.py --dry-run`: passed after correction; no test command was detected for this skill repository, so `reports/unit-test-report.md` records status `blocked`.
- `python scripts/smoke-test.py --help`: passed.
- `node scripts/stress-test.js --help`: passed.
- `node scripts/stress-test.js --url <local temporary server> --total 5 --concurrency 2 --output reports/stress-test-report.md`: passed.
- `python scripts/validate-devguard.py`: passed and generated `reports/devguard-validation-report.md`.

Corrections made during validation:

- `scripts/run-tests.py` now exits successfully for `--dry-run` when no test command is detected, while still recording the validation status as `blocked` in the unit test report.
- `scripts/validate-devguard.py` was added to check required files, run safe script checks, run a temporary local HTTP stress check and write validation evidence.
- `scripts/validate-devguard.py` resolves executables with `shutil.which` so Windows command shims such as `npm.cmd` are detected correctly.

Blocked or not validated:

- No real project unit test suite was executed with `--run`, because this skill repository does not define a test command.
- Native integrations for Claude Code, Cursor, Gemini CLI, Copilot CLI and OpenCode were not runtime-tested; current compatibility remains prompt/context based.

Commands used:

```bash
python --version
py --version
node --version
npm --version
python scripts/detect-stack.py
python scripts/project-map.py
python scripts/run-tests.py --dry-run
python scripts/smoke-test.py --help
node scripts/stress-test.js --help
python scripts/validate-devguard.py
```

## Adaptation Notes

Laravel/PHP:

- Detects `composer.json`, `artisan`, `phpunit.xml`, Pest and Laravel migrations.
- Likely tests: `php artisan test`, `vendor/bin/pest`, `vendor/bin/phpunit`.
- Smoke checks usually target web routes and API endpoints.

Node.js:

- Detects `package.json`, npm/yarn/pnpm, Jest, Vitest, Vite, Next, React and Vue.
- Uses package scripts when present.
- Smoke and stress scripts work well for local HTTP apps.

Python:

- Detects `pyproject.toml`, `requirements.txt`, pytest, Poetry and uv.
- Likely tests: `pytest`, `python -m pytest`, or configured project commands.
- Smoke checks can target FastAPI, Flask, Django or CLI endpoints through explicit config.

## Limits

- DevGuard does not replace human review.
- The stress script is a basic diagnostic, not professional performance testing.
- Test detection is heuristic and should be confirmed by the agent.
- Agent-specific installation formats may require local adaptation.
- Compatibility is documented as guidance unless verified in your exact tool/runtime.

## Roadmap

- Add richer route discovery for Laravel, Express, FastAPI and Spring.
- Add optional JSON output for CI usage.
- Add adapters for agent-specific command registration.
- Add example smoke configs for common stacks.
- Add report aggregation into a single evidence pack.
