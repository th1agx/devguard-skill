---
name: devguard-skill
description: Cross-agent development discipline for AI coding agents. Use when implementing or reviewing software changes with Spec-Driven Development, project mapping, task planning, controlled implementation, unit tests, smoke checks, basic stress checks and evidence-based final reporting across Claude Code, Codex, Cursor, Gemini CLI, Copilot CLI, OpenCode or generic LLM coding agents.
---

# DevGuard Skill

Use DevGuard to keep software changes grounded, scoped and verifiable.

## Principles

- Map before planning.
- Plan before implementation.
- Implement the smallest useful slice.
- Test when a test path exists.
- Never invent validation.
- Report evidence, failures and blockers plainly.
- Keep the workflow tool-agnostic.

## Required Workflow

1. Understand the user's request and current project state.
2. Run or manually perform `/map-project`.
3. Create or update a spec with `/spec-task`.
4. Create an implementation plan with `/plan-task`.
5. Implement one controlled slice with `/implement-slice`.
6. Run unit tests with `/run-unit-tests` when possible.
7. Run smoke checks with `/run-smoke-tests` when meaningful.
8. Run `/run-stress-test` only for HTTP paths where load behavior matters.
9. Review changes with `/review-changes`.
10. Deliver `/final-report`.

For tiny documentation-only changes, keep the workflow lightweight but still state scope and evidence.

## Evidence Requirements

For every validation claim, record:

- The exact command or manual check.
- The working directory or target.
- The status: passed, failed, blocked or not run.
- The key output or observable result.
- The reason for any failure, blocker or skipped check.

Never convert a dry-run suggestion into a passed test. If a helper script discovers a command but does not run it, report it as suggested only.

## Safety Rules

- Do not change unrelated files.
- Do not refactor opportunistically.
- Do not alter business behavior, public APIs, database schemas or UI layout outside the approved scope.
- Do not claim a command ran unless it actually ran.
- Do not claim a test passed without recording the command and result.
- If a command cannot run, record the reason and any missing dependency.
- If tests fail, investigate the likely cause before patching.
- If the code area is critical, locate related routes, controllers, services, models, migrations, tests and config before editing.
- If requirements are ambiguous and a safe assumption is not possible, ask a concise question.
- If installing DevGuard inside a project affects test discovery or build tooling, document it and prefer explicit test paths or a tooling-ignored skill folder.

## Commands

### /map-project

Objective: identify stack, project structure, important files, run commands and test commands.

Input: project root path, optional task context.

Output: project map using `templates/task-map.md`.

Checklist:

- Detect languages and frameworks.
- Detect package managers.
- Detect tests and scripts.
- Locate routes, controllers, services, models, migrations, configs and tests when present.
- Record likely local run commands.

Useful script:

```bash
python devguard-skill/scripts/project-map.py . --output reports/task-map.md
```

### /spec-task

Objective: turn the request into a clear specification.

Input: user request and project map.

Output: `templates/spec.md` filled for the task.

Checklist:

- State goal and non-goals.
- Separate functional and non-functional requirements.
- Define acceptance criteria.
- List risks and assumptions.
- List likely affected files.

### /plan-task

Objective: define a minimal safe implementation plan.

Input: spec and current project evidence.

Output: `templates/implementation-plan.md`.

Checklist:

- Break work into small steps.
- Identify dependencies.
- Define validation checkpoints.
- Prefer additive or localized changes.
- Include rollback considerations for risky changes.

### /implement-slice

Objective: make the smallest scoped change that satisfies the plan.

Input: approved plan step.

Output: code changes and decision notes.

Checklist:

- Read related code before editing.
- Modify only necessary files.
- Keep style consistent with the project.
- Record why each material change exists.
- Avoid hidden behavior changes.

### /run-unit-tests

Objective: detect and run or suggest the correct test command.

Input: project root and optional explicit command.

Output: `reports/unit-test-report.md`.

Useful script:

```bash
python devguard-skill/scripts/run-tests.py . --dry-run
python devguard-skill/scripts/run-tests.py . --run
```

### /run-smoke-tests

Objective: verify core routes, endpoints or commands after the change.

Input: smoke config file.

Output: `reports/smoke-test-report.md`.

Useful script:

```bash
python devguard-skill/scripts/smoke-test.py smoke.json
```

Minimal config:

```json
{
  "checks": [
    { "name": "health", "url": "http://127.0.0.1:3000/health", "expected_status": 200 }
  ]
}
```

### /run-stress-test

Objective: run a small HTTP load probe when performance or concurrency matters.

Input: URL, total requests, concurrency and timeout.

Output: `reports/stress-test-report.md`.

Useful script:

```bash
node devguard-skill/scripts/stress-test.js --url http://localhost:3000 --total 100 --concurrency 10
```

This is not a replacement for professional load testing.

### /review-changes

Objective: review diff, scope, tests, risks and evidence.

Input: git diff and reports.

Output: `templates/review-report.md`.

Checklist:

- List changed files.
- Check whether implementation matches spec.
- Check for unintended behavior changes.
- Record test evidence and gaps.
- List residual risks.

### /final-report

Objective: provide a concise delivery report.

Input: spec, plan, diff, commands and validation reports.

Output: final response using `templates/final-report.md`.

Required sections:

- Summary.
- Files changed.
- Validation evidence.
- Failed, blocked or not-run checks.
- Residual risks.
- Next steps when useful.

## Completion Criteria

A DevGuard task is complete only when:

- The final change is scoped to the request.
- The agent can explain what changed and why.
- Tests or checks were run, or blockers were documented.
- A final evidence report exists.
- No validation is invented.

## Reference Files

- Read `docs/workflow.md` for the full operating path.
- Read `docs/commands.md` for command contracts.
- Read `docs/agent-compatibility.md` for agent-specific usage notes.
- Use `templates/` for reports.
- Use `scripts/` only as helpers; inspect or override them when project-specific commands are clearer.
