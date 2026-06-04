# Agent Compatibility

DevGuard is tool-agnostic. The source of truth is `SKILL.md`, Markdown templates and helper scripts.

## Claude Code

Status: compatible by prompt/context usage. Tool-specific plugin registration is not implemented.

Use:

```text
Use .devguard/SKILL.md. Follow DevGuard from map to final evidence.
```

## Codex

Status: compatible as a Codex skill folder or project-local workflow.

Use:

```text
Use DevGuard Skill. Read ./devguard-skill/SKILL.md and execute the workflow.
```

## Cursor

Status: compatible by project context and chat instructions. Native rule packaging is future work.

Use:

```text
Apply DevGuard Skill from ./devguard-skill/SKILL.md for this task.
```

## Gemini CLI

Status: compatible by prompt/context usage. Native extension packaging is future work.

## GitHub Copilot CLI

Status: compatible by manual prompt usage. Native command registration is future work.

## OpenCode

Status: compatible by prompt/context usage. Native plugin packaging is future work.

## Compatibility Rule

Do not claim a tool-specific integration is supported unless it has been tested in that tool. Say "compatible by prompt/context usage" unless a native adapter exists and has been validated.

