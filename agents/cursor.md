# Cursor Guide

DevGuard currently works in Cursor by chat context or project rules. It is not packaged as native Cursor rules.

## How To Load

Add DevGuard to a tooling-safe folder such as:

```text
.devguard/
```

Then tell Cursor Chat to use:

```text
.devguard/SKILL.md
```

## Recommended Prompt

```text
Apply DevGuard Skill from .devguard/SKILL.md. Create a project map, spec and implementation plan before editing. Keep changes scoped and provide validation evidence.
Task: <describe the task>
```

## Limitations

- Cursor must be pointed at `SKILL.md`.
- DevGuard does not add native UI commands.
- Large codebases may require the user to attach relevant files explicitly.

## How To Check Compliance

- Ask Cursor to produce or update reports in `reports/`.
- Verify it did not skip tests or invent validation.
- Use `docs/compliance-score.md`.

