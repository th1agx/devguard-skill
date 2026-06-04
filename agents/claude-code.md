# Claude Code Guide

DevGuard currently works with Claude Code by context/prompt. It is not a native Claude Code plugin.

## How To Load

Place DevGuard in the project, preferably:

```text
.devguard/
```

Then reference:

```text
.devguard/SKILL.md
```

## Recommended Prompt

```text
Use DevGuard Skill from .devguard/SKILL.md. Follow map -> spec -> plan -> implement -> test -> review -> final report. Do not claim tests passed without command output.
Task: <describe the task>
```

## Limitations

- Claude Code must have `SKILL.md` in context.
- DevGuard does not force compliance automatically.
- Native hooks or commands are not implemented.

## How To Check Compliance

- Look for a project map before edits.
- Confirm a spec and plan exist before implementation.
- Verify exact test/smoke commands and outputs.
- Score the result with `docs/compliance-score.md`.

