# DevGuard Proposal

## Objective

DevGuard Skill gives AI coding agents a reusable development discipline for real projects: map context, define a spec, plan a small change, implement carefully, validate with tests and deliver evidence.

## Target Users

- Developers using AI coding agents.
- Teams that want lightweight quality control without a large process.
- Solo builders who need agents to stop skipping context and validation.
- Maintainers reviewing agent-authored changes.

## Problems Solved

- Agents start coding before understanding the project.
- Specs and plans live only in chat.
- Tests are skipped or misreported.
- Smoke checks are informal.
- Final delivery lacks evidence and residual risk.
- Workflows are tied to one agent tool.

## When To Use

- Feature implementation.
- Bug fixes.
- Refactors with behavior risk.
- API, database, auth, payment or user-flow changes.
- Any change where validation evidence matters.

## When Not To Use

- Tiny typo changes where a full workflow would be wasteful.
- Pure brainstorming with no implementation.
- Emergency hotfixes where the user explicitly asks for direct action. Even then, record evidence after the patch.

## Supported Agent Surface

DevGuard should be usable by Claude Code, Codex, Cursor, Gemini CLI, Copilot CLI, OpenCode and generic LLMs because it is based on plain Markdown, prompts and scripts.

## Tool-Agnostic Design

- No required proprietary command registry.
- No required hooks.
- No required cloud service.
- Scripts use Python standard library and Node built-ins.
- Agent-specific docs are optional adapters, not the core workflow.

