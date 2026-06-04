# Commands

These are reusable command contracts. They can be invoked as slash commands, chat commands or plain prompts.

## /map-project

Objective: create a technical map.

Input: project root and optional task context.

Output: task map report.

Safety: do not infer missing facts as confirmed.

Example:

```text
/map-project root=. task="Add API validation for checkout"
```

## /spec-task

Objective: convert user intent into a spec.

Input: request and project map.

Output: spec report.

Safety: mark assumptions explicitly.

Example:

```text
/spec-task "Add retry handling to payment webhook processing"
```

## /plan-task

Objective: define a minimal implementation plan.

Input: spec and code context.

Output: implementation plan.

Safety: avoid large multi-area changes.

Example:

```text
/plan-task using reports/spec.md
```

## /implement-slice

Objective: implement one planned slice.

Input: plan step.

Output: code changes and decision notes.

Safety: stop if the implementation requires a scope change.

Example:

```text
/implement-slice step="Add validation rule and unit tests"
```

## /run-unit-tests

Objective: run or suggest tests.

Input: project root.

Output: unit test report.

Safety: never mark tests passed from dry-run output.

Note: if the installed `devguard-skill/` folder is discovered by the project's test runner, prefer an explicit test command that targets the app tests only, then record that command in the evidence.

Example:

```text
/run-unit-tests root=. mode=run
```

## /run-smoke-tests

Objective: verify important user/API/CLI paths.

Input: smoke config or checklist.

Output: smoke report.

Safety: identify external services and auth requirements before hitting endpoints.

Example:

```text
/run-smoke-tests config=smoke.json
```

Minimal JSON config:

```json
{
  "checks": [
    { "name": "health", "url": "http://127.0.0.1:3000/health", "expected_status": 200 }
  ]
}
```

## /run-stress-test

Objective: basic local HTTP load probe.

Input: URL, total requests, concurrency, timeout.

Output: stress report.

Safety: do not stress production unless explicitly approved.

Example:

```text
/run-stress-test url=http://localhost:3000/health total=100 concurrency=10
```

## /review-changes

Objective: review diff and evidence.

Input: git diff, reports and task context.

Output: review report.

Safety: list residual risks instead of hiding them.

Example:

```text
/review-changes
```

## /final-report

Objective: deliver concise evidence-based summary.

Input: reports, commands, diff summary.

Output: final report.

Safety: separate implemented work from future suggestions.

Example:

```text
/final-report
```

## DevGuard Self-Validation Script

Objective: validate the DevGuard Skill repository itself.

Input: DevGuard root path.

Output: `reports/devguard-validation-report.md`.

Safety: runs only safe checks and does not execute project tests with `--run`.

Example:

```bash
python scripts/validate-devguard.py
```
