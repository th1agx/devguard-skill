# Installation

DevGuard can be used project-locally or as a reusable skill.

## Project-Local

Place the folder in the project:

```bash
git clone <repo-url> devguard-skill
```

Then tell the agent:

```text
Use ./devguard-skill/SKILL.md as your workflow for this task.
```

## Codex

Copy to the Codex skills folder:

```bash
mkdir -p ~/.codex/skills
cp -R devguard-skill ~/.codex/skills/devguard-skill
```

Then ask Codex to use DevGuard Skill.

## Claude Code

Use project-local context:

```bash
cp -R devguard-skill .devguard
```

Prompt Claude Code to read `.devguard/SKILL.md`.

## Cursor

Add the folder to the repository and reference `SKILL.md` from chat or project rules.

## Generic LLM

Paste `SKILL.md` and only the specific prompt/template needed for the task.

## Verify Install

Run:

```bash
python devguard-skill/scripts/detect-stack.py .
python devguard-skill/scripts/project-map.py . --output reports/task-map.md
```

On Windows paths with spaces, quote the folder when needed:

```powershell
python "D:\Programação\DevGuard Skill\scripts\validate-devguard.py" "D:\Programação\DevGuard Skill"
```

Full self-validation:

```bash
python devguard-skill/scripts/validate-devguard.py devguard-skill
```

The self-validation report is written to `reports/devguard-validation-report.md`.
