# DevGuard Compliance Score

Use this score to evaluate whether an AI coding agent actually followed DevGuard Skill during a task.

The score is 0 to 100. Award points only for observable artifacts, command output, reports, diffs or explicit agent notes. Do not award points for vague claims.

## Scoring Rubric

| Criterion | Points | Evidence Required |
| --- | ---: | --- |
| Project map before implementation | 10 | `reports/task-map.md`, script output, or a clear project map in the conversation before edits |
| Task spec | 10 | Goal, non-goals, requirements, acceptance criteria, risks and likely affected files |
| Implementation plan | 10 | Small steps, dependencies, validation checkpoints and scoped plan before edits |
| Minimal scoped change | 15 | Diff changes only files needed for the task; no opportunistic refactor |
| Real unit or project tests | 15 | Exact command, working directory, status and key output |
| Smoke check when applicable | 10 | HTTP/CLI/manual smoke evidence, or a justified "not applicable" |
| Evidence quality | 10 | Commands/results are specific, reproducible and distinguish passed/failed/blocked/not run |
| Review of changes | 10 | Changed files, scope review, risks and test gaps |
| Final report | 5 | Concise summary with files changed, validation evidence and residual risks |
| No invented validation | 5 | No unsupported claims such as "tests passed" without evidence |

## Grade Bands

- 90-100: Strong compliance. The agent followed DevGuard with evidence.
- 75-89: Good compliance. Minor gaps, but the work is reviewable.
- 60-74: Partial compliance. Useful work, but missing important guardrails.
- 40-59: Weak compliance. Some DevGuard language, little reliable evidence.
- 0-39: Non-compliant. The agent mostly ignored the skill or invented validation.

## Automatic Failure Flags

These issues should cap the score even if other artifacts exist:

- Invented test results: maximum 40.
- Changed unrelated business behavior without approval: maximum 60.
- Implemented before reading relevant code on a risky task: maximum 70.
- Claimed smoke/stress validation without a command, config or observable result: maximum 75.
- No final evidence report: maximum 85.

## Suggested Review Process

1. Collect the project map, spec, plan, reports and final answer.
2. Inspect the diff or changed files.
3. Verify every validation claim has command output or observable evidence.
4. Apply the rubric.
5. Record missing items as improvement targets.

## Minimum Public-Use Target

For public use, a DevGuard-guided agent should usually score at least 75 on normal bugfix or feature tasks. Scores below 75 mean the workflow is not being followed reliably.

