<p align="center">
  <img src="assets/devguard-skill-banner.png" alt="DevGuard Skill banner" width="100%">
</p>

<h1 align="center">DevGuard Skill</h1>

<p align="center">
  🛡️ A cross-agent development discipline skill for SDD, planning, testing, smoke checks, stress checks and evidence-based delivery.
</p>

<p align="center">
  <a href="https://github.com/th1agx/devguard-skill/actions/workflows/validate.yml">
    <img alt="Validation" src="https://img.shields.io/github/actions/workflow/status/th1agx/devguard-skill/validate.yml?label=validation&style=for-the-badge">
  </a>
  <a href="LICENSE">
    <img alt="MIT License" src="https://img.shields.io/badge/license-MIT-22c55e?style=for-the-badge">
  </a>
  <img alt="Python" src="https://img.shields.io/badge/python-3.12%2B-3776ab?style=for-the-badge&logo=python&logoColor=white">
  <img alt="Node.js" src="https://img.shields.io/badge/node.js-20%2B-339933?style=for-the-badge&logo=nodedotjs&logoColor=white">
  <a href="https://www.linkedin.com/in/thiagofilipeantunes/">
    <img alt="LinkedIn Thiago Filipe" src="https://img.shields.io/badge/LinkedIn-Thiago%20Filipe-0a66c2?style=for-the-badge&logo=linkedin&logoColor=white">
  </a>
</p>

<p align="center">
  <strong>🧭 Mapear.</strong>
  <strong>📋 Especificar.</strong>
  <strong>🧩 Planejar.</strong>
  <strong>⚙️ Construir.</strong>
  <strong>🧪 Testar.</strong>
  <strong>🔍 Revisar.</strong>
</p>

<p align="center">
  Criado por <a href="https://www.linkedin.com/in/thiagofilipeantunes/">Thiago Filipe</a>.
</p>

Uma skill de disciplina de desenvolvimento para agentes de IA, focada em SDD, planejamento, testes, smoke tests, stress tests e entrega baseada em evidências.

DevGuard Skill é um workflow prático para agentes de desenvolvimento como Claude Code, Codex, Cursor, Gemini CLI, Copilot CLI, OpenCode e outros LLMs/coding agents. Ela funciona por contexto/prompt usando o arquivo `SKILL.md`; não há integração nativa obrigatória com uma ferramenta específica.

## 🎯 Problema Que Resolve

Agentes de IA muitas vezes avançam rápido demais: inferem arquitetura a partir de poucos arquivos, pulam testes, editam arquivos fora do escopo e entregam confiança sem evidência. A DevGuard adiciona um caminho leve e repetível:

1. Mapear o projeto.
2. Criar uma especificação.
3. Planejar uma pequena implementação.
4. Implementar a menor fatia útil.
5. Rodar testes unitários quando existirem.
6. Rodar smoke checks quando fizer sentido.
7. Rodar stress checks básicos quando apropriado.
8. Revisar o diff e entregar evidências.

## 📦 O Que Está Incluído

- `SKILL.md`: instruções principais para o agente.
- `prompts/`: prompts reutilizáveis para planejamento, implementação, testes, revisão e evidências.
- `templates/`: templates Markdown preenchíveis para specs, planos e relatórios.
- `scripts/`: utilitários em Python e Node para detectar stack, mapear projeto, sugerir/rodar testes, smoke checks e stress checks.
- `docs/`: instalação, workflow, comandos e compatibilidade.
- `examples/`: notas de adaptação para Laravel, Node e Python.

## 🧠 Core E Tools

DevGuard Skill Core:

- `SKILL.md`
- `prompts/`
- `templates/`
- Workflow map -> spec -> plan -> implement -> test -> review -> final report

DevGuard Tools:

- `scripts/detect-stack.py`
- `scripts/project-map.py`
- `scripts/run-tests.py`
- `scripts/smoke-test.py`
- `scripts/stress-test.js`
- `scripts/validate-devguard.py`

A skill pode ser usada sem scripts, desde que o agente carregue `SKILL.md` no contexto e siga o workflow manualmente. Os scripts ajudam a produzir evidências, reduzir ambiguidade e automatizar checks básicos.

## 🚀 Instalação Em Um Projeto

Instalação recomendada dentro de um projeto:

```bash
git clone https://github.com/th1agx/devguard-skill.git .devguard
```

Depois diga ao agente:

```text
Use ./.devguard/SKILL.md as the workflow for this task.
```

Também é seguro instalar em `tools/devguard-skill/` quando o projeto já usa `.devguard/` para outra finalidade.

Evite instalar em `devguard-skill/` na raiz quando o projeto usa test runners ou build tools que varrem subpastas automaticamente. Alguns runners podem descobrir arquivos auxiliares pelo nome, especialmente em projetos Node.js. Use `devguard-skill/` na raiz apenas quando você souber que a ferramenta de testes/build ignora essa pasta ou quando quiser compatibilidade direta com exemplos antigos.

Instalação global para Codex no Linux, macOS ou Git Bash:

```bash
mkdir -p ~/.codex/skills
git clone https://github.com/th1agx/devguard-skill.git ~/.codex/skills/devguard-skill
```

Instalação global para Codex no Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force "$HOME\.codex\skills"
git clone https://github.com/th1agx/devguard-skill.git "$HOME\.codex\skills\devguard-skill"
```

Usar como Git submodule:

```bash
git submodule add https://github.com/th1agx/devguard-skill.git .devguard
```

Baixar ZIP pelo GitHub:

- Abra https://github.com/th1agx/devguard-skill
- Clique em `Code`.
- Clique em `Download ZIP`.
- Extraia dentro do projeto.
- Renomeie a pasta extraída para `.devguard` ou mova para `tools/devguard-skill`.

## 🤖 Uso Com Claude Code

Exemplo de prompt:

```text
Use DevGuard Skill from ./.devguard/SKILL.md. First map this project, then create a spec and implementation plan before changing code. Do not claim tests passed without command output.
Task: add password reset request rate limiting.
```

## 🧑‍💻 Uso Com Codex

Exemplo de prompt:

```text
Use the DevGuard Skill in ./devguard-skill. Follow its map -> spec -> plan -> implement -> test -> review workflow. Implement only the smallest safe slice.
Task: fix the API validation bug described below...
```

## ✨ Uso Com Cursor

Exemplo de prompt:

```text
Apply DevGuard Skill. Use ./devguard-skill/SKILL.md as the working method. Produce a spec, plan and final evidence report. Keep changes scoped.
Task: refactor the invoice calculation tests to cover discounts.
```

## 🌐 Uso Genérico Com Qualquer LLM

Cole o `SKILL.md` ou referencie o arquivo como contexto do projeto. Peça para o agente usar os workflows em formato de comando:

- `/map-project`
- `/spec-task`
- `/plan-task`
- `/implement-slice`
- `/run-unit-tests`
- `/run-smoke-tests`
- `/run-stress-test`
- `/review-changes`
- `/final-report`

## 🛠️ Exemplos De Scripts

Detectar stack:

```bash
python .devguard/scripts/detect-stack.py .
```

Criar mapa técnico do projeto:

```bash
python .devguard/scripts/project-map.py . --output reports/task-map.md
```

Sugerir testes sem executar:

```bash
python .devguard/scripts/run-tests.py . --dry-run
```

Rodar testes detectados e salvar relatório:

```bash
python .devguard/scripts/run-tests.py . --run
```

Rodar smoke checks a partir de uma config JSON:

```bash
python .devguard/scripts/smoke-test.py smoke.json --output reports/smoke-test-report.md
```

Rodar stress check básico:

```bash
node .devguard/scripts/stress-test.js --url http://localhost:3000 --total 100 --concurrency 10 --timeout 5000
```

Validar a DevGuard:

```bash
python .devguard/scripts/validate-devguard.py .devguard
```

## 📈 Maturity Status

Current status: **Practical skill with helper scripts**.

- Not yet a native integration for Claude Code, Cursor, Gemini CLI, OpenCode or Copilot CLI.
- Requires `SKILL.md` to be loaded in the agent context.
- Validated in a Node.js test project with a real bugfix, unit tests, smoke test and stress probe.
- CI validation is active through GitHub Actions on Ubuntu and Windows.
- Public initial use is reasonable when users understand that DevGuard guides agents by instruction/context and does not force LLM compliance automatically.

## ✅ Real-World Validation

A DevGuard foi validada em um projeto Node.js separado, criado em ambiente local para simular um usuário externo instalando a skill pela primeira vez.

- Projeto de teste: API Node.js pequena com `node --test`, endpoint `/discount`, endpoint `/health` e bug proposital no cálculo de desconto.
- Instalação testada: `git clone https://github.com/th1agx/devguard-skill.git devguard-skill` dentro do projeto.
- Scripts testados no projeto real: `detect-stack.py`, `project-map.py`, `run-tests.py --dry-run`, `run-tests.py --run`, `smoke-test.py` e `stress-test.js`.
- Resultado: a skill foi utilizável como workflow prático com scripts auxiliares; o bug foi corrigido seguindo map -> spec -> plan -> implement -> test -> smoke -> stress -> review -> final report.
- Limitação confirmada: a skill só orienta o agente se `SKILL.md` for carregado no contexto. Ela funciona por instrução/prompt/contexto, não por mágica.

Relatório completo: [reports/devguard-real-world-validation.md](reports/devguard-real-world-validation.md).

## 📊 Compliance Evaluation

Use [docs/compliance-score.md](docs/compliance-score.md) para pontuar de 0 a 100 se um agente realmente seguiu a DevGuard. Use [evals/agent-compliance-scenarios.md](evals/agent-compliance-scenarios.md) para testar cenários mínimos de bugfix Node, bugfix Python e alteração web/API com smoke test.

## 🧪 Status De Validação

Validado em 2026-06-04 em ambiente local de desenvolvimento Windows.

Ambiente:

- `python --version`: Python 3.12.10
- `py --version`: Python 3.12.10
- `node --version`: v20.17.0
- `npm --version`: 10.8.2

Scripts testados:

- `python scripts/detect-stack.py`: passou.
- `python scripts/project-map.py`: passou e gerou `reports/task-map.md`.
- `python scripts/run-tests.py --dry-run`: passou após correção; nenhum comando de teste foi detectado neste repositório, então `reports/unit-test-report.md` registra status `blocked`.
- `python scripts/smoke-test.py --help`: passou.
- `node scripts/stress-test.js --help`: passou.
- `node scripts/stress-test.js --url <servidor local temporário> --total 5 --concurrency 2 --output reports/stress-test-report.md`: passou.
- `python scripts/validate-devguard.py`: passou e gerou `reports/devguard-validation-report.md`.

Correções feitas durante a validação:

- `scripts/run-tests.py` agora sai com sucesso em `--dry-run` quando nenhum comando de teste é detectado, mas ainda registra status `blocked` no relatório de testes.
- `scripts/validate-devguard.py` foi adicionado para verificar arquivos obrigatórios, rodar checks seguros, executar um stress check contra servidor HTTP local temporário e escrever evidências.
- `scripts/validate-devguard.py` usa `shutil.which` para detectar corretamente shims do Windows, como `npm.cmd`.

Bloqueado ou não validado:

- Nenhuma suíte real de testes do projeto foi executada com `--run`, porque este repositório de skill não define comando de teste.
- Integrações nativas para Claude Code, Cursor, Gemini CLI, Copilot CLI e OpenCode não foram testadas em runtime; a compatibilidade atual é por contexto/prompt.

Comandos usados:

```bash
python --version
py --version
node --version
npm --version
python scripts/detect-stack.py
python scripts/project-map.py
python scripts/run-tests.py --dry-run
python scripts/smoke-test.py --help
node scripts/stress-test.js --help
python scripts/validate-devguard.py
```

## 🧬 Notas De Adaptação

Laravel/PHP:

- Detecta `composer.json`, `artisan`, `phpunit.xml`, Pest e migrations Laravel.
- Testes prováveis: `php artisan test`, `vendor/bin/pest`, `vendor/bin/phpunit`.
- Smoke checks normalmente miram rotas web e endpoints de API.

Node.js:

- Detecta `package.json`, npm/yarn/pnpm, Jest, Vitest, Vite, Next, React e Vue.
- Usa scripts do `package.json` quando existem.
- Scripts de smoke e stress funcionam bem para apps HTTP locais.

Python:

- Detecta `pyproject.toml`, `requirements.txt`, pytest, Poetry e uv.
- Testes prováveis: `pytest`, `python -m pytest` ou comandos configurados no projeto.
- Smoke checks podem mirar FastAPI, Flask, Django ou endpoints definidos em config.

## ⚠️ Limitações

- DevGuard não substitui revisão humana.
- O script de stress é um diagnóstico básico, não um teste profissional de performance.
- A detecção de testes é heurística e deve ser confirmada pelo agente.
- Formatos de instalação específicos de agentes podem exigir adaptação local.
- Compatibilidade é documentada como orientação, exceto quando validada no runtime exato da ferramenta.

## 📄 License

Este projeto é licenciado sob a MIT License. Consulte o arquivo [LICENSE](LICENSE) para detalhes.

## 🗺️ Roadmap

- Adicionar descoberta mais rica de rotas para Laravel, Express, FastAPI e Spring.
- Adicionar saída JSON opcional para uso em CI.
- Adicionar adapters para registro de comandos específicos por agente.
- Adicionar configs de smoke test para stacks comuns.
- Agregar relatórios em um pacote único de evidências.
