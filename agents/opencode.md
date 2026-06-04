# OpenCode Guide

DevGuard currently works with OpenCode by prompt/context. Native OpenCode packaging is future work.

## How To Load

Install DevGuard in a tooling-safe folder:

```text
.devguard/
```

Reference:

```text
.devguard/SKILL.md
```

## Recommended Prompt

```text
Use DevGuard Skill from .devguard/SKILL.md. Follow map, spec, plan, implementation, tests, review and final evidence report.
Task: <describe the task>
```

## Limitations

- OpenCode must load `SKILL.md` or receive its contents.
- DevGuard does not enforce compliance automatically.
- Native OpenCode commands are not included.

## How To Check Compliance

- Require a final report with commands and evidence.
- Confirm no validation was invented.
- Score the run with `docs/compliance-score.md`.

