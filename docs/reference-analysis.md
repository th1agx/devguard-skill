# Reference Analysis

This analysis is conceptual. DevGuard does not copy text, command names, templates or implementation from the referenced repositories.

## github/spec-kit

Problem solved: Spec Kit provides a structured Spec-Driven Development workflow for AI-assisted software work. It shifts the agent from immediate coding into staged artifacts such as specification, planning, tasks and implementation.

Structure observed: the repository is organized around CLI tooling, templates, workflows, docs, integrations, presets and tests. Its strongest pattern is artifact progression: each phase produces a Markdown artifact that informs the next phase.

Ideas to reuse conceptually:

- Treat the spec as a first-class artifact.
- Make plan and task breakdown explicit before implementation.
- Use templates and checklists to reduce vague prompting.
- Support multiple AI coding agents from one underlying workflow.

Ideas to avoid:

- A heavy setup path for users who only need disciplined task execution.
- Too many framework-specific extension layers in the first version.
- Assuming the user wants a full SDD ceremony for tiny changes.

DevGuard adaptation: keep the spec-first discipline, but add practical project mapping, test evidence and smoke/stress validation as default quality gates.

## Chachamaru127/claude-code-harness

Problem solved: Claude Code Harness creates a disciplined delivery loop around Claude Code and related agents. It emphasizes plan, work, review and release evidence.

Structure observed: the repository includes agent-specific folders, plugins, skills, scripts, docs, templates, hooks, tests and configuration files. It separates supported, candidate and internal-compatible tool paths.

Ideas to reuse conceptually:

- Make evidence a deliverable, not an afterthought.
- Keep implementation bounded to an approved slice.
- Separate planning, execution, review and release-style reporting.
- Be honest about compatibility tiers.

Ideas to avoid:

- Depending on a single agent runtime.
- Requiring hooks or plugin systems before the method is useful.
- Overbuilding governance for small project teams.

DevGuard adaptation: keep the plan/work/review/evidence loop, but expose it as plain Markdown, prompts and portable helper scripts.

## obra/superpowers

Problem solved: Superpowers packages reusable agent skills and development methodology so many coding tools can share consistent procedures.

Structure observed: the repository includes skills, docs, plugin manifests, agent-facing files, hooks, scripts and tests across multiple coding-agent surfaces.

Ideas to reuse conceptually:

- Design skills as modular, reusable procedures.
- Keep agent instructions readable and portable.
- Provide tool-specific adapters without making them the core product.
- Test skill triggering and usage patterns.

Ideas to avoid:

- Making DevGuard a broad skill collection too early.
- Hiding the main workflow behind many specialized skills.
- Tying quality discipline to a plugin marketplace.

DevGuard adaptation: ship one focused cross-agent skill for development quality, with optional docs for agent-specific adoption.

## DevGuard Positioning

DevGuard combines three conceptual threads:

- Spec Kit's spec-first artifact flow.
- Harness-style implementation discipline and evidence.
- Superpowers-style portable skill packaging.

The result is intentionally smaller: a practical folder that can be dropped into projects and used by many agents without requiring a proprietary runtime.

