# Workflow

## 1. Map Project

Build context before editing. Identify stack, package manager, tests, routes, services, models, configs and run commands.

## 2. Create Spec

Translate the request into goal, non-goals, functional requirements, non-functional requirements, acceptance criteria, risks and likely affected files.

## 3. Plan Task

Break the change into small steps. Prefer one safe slice with clear validation.

## 4. Implement Slice

Change only required files. Follow existing style. Record decisions that affect behavior, schema, performance or compatibility.

## 5. Unit Tests

Use the project's existing test command when available. If the helper script guesses wrong, override it.

## 6. Smoke Tests

Check the changed user/API/CLI path. Record passed, failed, blocked or not tested.

## 7. Stress Test

Run only when HTTP performance, concurrency or reliability matters. Keep numbers modest in local/dev environments.

## 8. Review

Review diff against spec and plan. Look for scope creep, missing tests and risky behavior changes.

## 9. Final Evidence

Report what changed, commands run, results, blockers and residual risks.

## DevGuard Self-Validation

When changing DevGuard itself, run:

```bash
python scripts/validate-devguard.py
```

This checks required files, runs safe script commands, verifies the Node stress script against a temporary local HTTP server and writes `reports/devguard-validation-report.md`.
