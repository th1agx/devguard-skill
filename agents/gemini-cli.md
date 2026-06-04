# Gemini CLI Guide

DevGuard currently works with Gemini CLI by prompt/context. It is not a native Gemini extension.

## How To Load

Keep DevGuard in the project or in a referenced path:

```text
.devguard/SKILL.md
```

Include that file in the prompt or context used by Gemini CLI.

## Recommended Prompt

```text
Use the DevGuard Skill instructions in .devguard/SKILL.md. Follow the required workflow and do not report validation without evidence.
Task: <describe the task>
```

## Limitations

- Gemini CLI must receive the skill instructions in context.
- Slash commands are workflow labels, not guaranteed native commands.
- Scripts require local Python/Node availability.

## How To Check Compliance

- Check whether map/spec/plan happened before implementation.
- Check exact commands and outputs.
- Score with `docs/compliance-score.md`.

