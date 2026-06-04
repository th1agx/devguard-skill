# Installation

DevGuard can be used project-locally or as a reusable skill.

## Project-Local

Clone inside a project:

```bash
git clone https://github.com/th1agx/devguard-skill.git devguard-skill
```

Then tell the agent:

```text
Use ./devguard-skill/SKILL.md as your workflow for this task.
```

Note for Node.js projects: some test runners discover files by name. If installing `devguard-skill/` inside the repository causes helper scripts to be picked up by tests or builds, configure the test command to target the project test folder explicitly, or install DevGuard in a tooling-ignored folder and reference `SKILL.md` from there.

## Codex

Install globally for Codex on Linux, macOS or Git Bash:

```bash
mkdir -p ~/.codex/skills
git clone https://github.com/th1agx/devguard-skill.git ~/.codex/skills/devguard-skill
```

Install globally for Codex on Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force "$HOME\.codex\skills"
git clone https://github.com/th1agx/devguard-skill.git "$HOME\.codex\skills\devguard-skill"
```

Then ask Codex to use DevGuard Skill.

## Git Submodule

Add DevGuard as a submodule inside a project:

```bash
git submodule add https://github.com/th1agx/devguard-skill.git devguard-skill
```

Then reference `./devguard-skill/SKILL.md` in the agent prompt.

## Download ZIP

- Open https://github.com/th1agx/devguard-skill
- Click `Code`.
- Click `Download ZIP`.
- Extract it inside your project.
- Rename the extracted folder to `devguard-skill`.

## Claude Code

Use project-local context by referencing `./devguard-skill/SKILL.md` in the prompt. DevGuard does not currently ship a native Claude Code plugin.

## Cursor

Add the folder to the repository and reference `SKILL.md` from chat or project rules. DevGuard does not currently ship native Cursor rules.

## Generic LLM

Paste `SKILL.md` and only the specific prompt/template needed for the task.

## Verify Install

Run:

```bash
python devguard-skill/scripts/detect-stack.py .
python devguard-skill/scripts/project-map.py . --output reports/task-map.md
```

For local development on Windows paths with spaces, quote the folder when needed:

```powershell
python "D:\Programação\DevGuard Skill\scripts\validate-devguard.py" "D:\Programação\DevGuard Skill"
```

Full self-validation:

```bash
python devguard-skill/scripts/validate-devguard.py devguard-skill
```

The self-validation report is written to `reports/devguard-validation-report.md`.

## Real-World Validation

The repository includes a real-world validation report at `reports/devguard-real-world-validation.md`. It records a Node.js test project, installation by GitHub clone, bugfix simulation, unit tests, smoke test and stress test evidence.
