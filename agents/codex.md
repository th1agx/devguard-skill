# Codex Guide

DevGuard can be used as a Codex skill folder or as project-local context.

## How To Load

Project-local:

```text
Use .devguard/SKILL.md for this task.
```

Global Codex skill:

```bash
mkdir -p ~/.codex/skills
git clone https://github.com/th1agx/devguard-skill.git ~/.codex/skills/devguard-skill
```

## Recommended Prompt

```text
Use DevGuard Skill. First map the project, then create a spec and plan. Implement only the smallest safe slice and report real validation evidence.
Task: <describe the task>
```

## Limitations

- Compliance depends on Codex loading and following `SKILL.md`.
- Scripts are helpers, not required for every task.
- Native project-specific adapters are not included.

## How To Check Compliance

- Confirm the response includes map/spec/plan before code changes.
- Confirm final report lists files changed, commands run and residual risks.
- Apply `docs/compliance-score.md`.

