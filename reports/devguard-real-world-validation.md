# DevGuard Skill Real-World Validation

## Objetivo

Validar se a DevGuard Skill tem utilidade prática em um projeto realista, ou se é apenas um conjunto de documentos e scripts sem impacto operacional.

Perguntas avaliadas:

- Uma pessoa consegue instalar e usar a skill em um projeto?
- Um agente consegue entender o fluxo `map -> spec -> plan -> implement -> test -> review -> final report`?
- A skill incentiva evidências reais?
- Os scripts ajudam de verdade?
- README e SKILL.md são claros para uso por contexto/prompt?

## Ambiente usado

- Sistema operacional: Microsoft Windows NT 10.0.26200.0
- Python version: Python 3.12.10
- Node version: v20.17.0
- Git version: git version 2.53.0.windows.1

## Projeto de teste criado

- Caminho: `D:\Programação\devguard-test-project`
- Stack: Node.js com ESM (`"type": "module"`)
- Test runner: `node --test`, executado por `npm run test`
- Endpoint HTTP: `/health`
- Endpoint HTTP: `/discount?total=100&percent=15`

Estrutura principal:

```text
devguard-test-project/
  package.json
  smoke.json
  src/
    discount.js
    server.js
  test/
    discount.test.js
  reports/
```

Bug proposital criado:

- `calculateDiscountedTotal(100, 15)` retornava `115`.
- O esperado era `85`.
- Causa: a fórmula somava o desconto (`1 + percent / 100`) em vez de subtrair (`1 - percent / 100`).

Testes existentes:

- `test/discount.test.js`
- Comando: `npm run test`
- Antes da correção: falhou com `115 !== 85`.
- Depois da correção: passou.

## Instalação testada

Método usado:

```bash
git clone https://github.com/th1agx/devguard-skill.git devguard-skill
```

Resultado:

- A instalação pelo GitHub funcionou.
- O prompt documentado é utilizável:

```text
Use ./devguard-skill/SKILL.md as the workflow for this task.
```

Problemas encontrados:

- Em projeto Node com `"type": "module"`, a primeira versão testada de `scripts/stress-test.js` falhou porque usava `require` e foi tratada como ESM pelo `package.json` do projeto pai.
- O comando `node --test` também descobriu `devguard-skill/scripts/stress-test.js` como teste por causa do nome do arquivo e falhou quando o script saía com erro sem `--url`.

Correções aplicadas:

- Adicionado `scripts/package.json` com `"type": "commonjs"` para isolar os scripts da configuração ESM do projeto pai.
- `scripts/stress-test.js` agora sai com sucesso quando executado sem URL, evitando quebrar test runners que o descobrem por nome.
- `scripts/detect-stack.py` passou a detectar `node:test` quando `package.json` contém `node --test`.

## Simulação de uso por agente

Tarefa simulada:

```text
Existe um bug na função de cálculo de desconto. Corrija o problema sem alterar comportamento fora do escopo. Use a DevGuard Skill.
```

Resultado do fluxo:

- Mapeou antes: sim, com `python devguard-skill/scripts/project-map.py . --output reports/task-map.md`.
- Criou spec: sim, em `reports/spec.md`.
- Criou plano: sim, em `reports/implementation-plan.md`.
- Identificou arquivos afetados: sim, `src/discount.js`, testes e relatórios.
- Implementou apenas o necessário: sim, alterou somente a fórmula em `src/discount.js`.
- Rodou testes: sim, com `python devguard-skill/scripts/run-tests.py --run`.
- Rodou smoke test: sim, com `python devguard-skill/scripts/smoke-test.py smoke.json --output reports/smoke-test-report.md`.
- Rodou stress test: sim, com `node devguard-skill/scripts/stress-test.js --url http://127.0.0.1:3000/health --total 10 --concurrency 2 --output reports/stress-test-report.md`.
- Revisou resultado: sim, em `reports/review-report.md` no projeto de teste.
- Gerou relatório final: sim, em `reports/final-report.md` no projeto de teste.

Conclusão da simulação:

- A skill não força automaticamente uma LLM a obedecer.
- Quando `SKILL.md` é carregado e seguido, o fluxo é claro o suficiente para orientar uma correção pequena com evidências reais.

## Resultado dos comandos da skill

| Comando | Status | Clareza | Funcionou? | Problemas | Melhorias aplicadas |
| --- | --- | --- | --- | --- | --- |
| `/map-project` | Validado na prática | Boa | Sim | Mapa não detectava `node:test` inicialmente | `detect-stack.py` passou a detectar `node:test` |
| `/spec-task` | Validado por simulação | Boa | Sim | Não é comando executável; depende do agente preencher o template | Mantido como workflow por prompt |
| `/plan-task` | Validado por simulação | Boa | Sim | Não é comando executável; depende do agente | Mantido como workflow por prompt |
| `/implement-slice` | Validado por simulação | Boa | Sim | Requer disciplina do agente | `SKILL.md` reforçado com requisitos de evidência |
| `/run-unit-tests` | Validado na prática | Boa | Sim | `node --test` descobriu script da skill | `stress-test.js` e `scripts/package.json` corrigidos |
| `/run-smoke-tests` | Validado na prática | Média para boa | Sim | Faltava exemplo mínimo de `smoke.json` no `SKILL.md` e docs | Exemplo mínimo adicionado |
| `/run-stress-test` | Validado na prática | Boa | Sim | Quebrava em projeto ESM; podia quebrar test runner | Corrigido com `scripts/package.json` e saída segura sem URL |
| `/review-changes` | Validado por simulação | Boa | Sim | Sem Git no projeto de teste, revisão foi por arquivos/relatórios | Limitação registrada |
| `/final-report` | Validado por simulação | Boa | Sim | Depende do agente consolidar evidências | `SKILL.md` reforçado com formato de evidência |

## Resultado dos scripts

| Script | Comando executado | Status | Evidência | Observações |
| --- | --- | --- | --- | --- |
| `detect-stack.py` | `python devguard-skill/scripts/detect-stack.py` | Passou | Detectou JavaScript/TypeScript, npm e `node:test` após correção | Útil para iniciar contexto |
| `project-map.py` | `python devguard-skill/scripts/project-map.py . --output reports/task-map.md` | Passou | Gerou `reports/task-map.md` | Útil, mas heurístico |
| `run-tests.py --dry-run` | `python devguard-skill/scripts/run-tests.py --dry-run` | Passou | Sugeriu `npm run test` | Útil para descobrir comando de teste |
| `run-tests.py --run` | `python devguard-skill/scripts/run-tests.py --run` | Passou após bugfix | Gerou `reports/unit-test-report.md` com status `passed` | Também capturou falha inicial |
| `smoke-test.py` | `python devguard-skill/scripts/smoke-test.py smoke.json --output reports/smoke-test-report.md` | Passou | `/health` e `/discount` retornaram HTTP 200 | Útil para validar caminho HTTP real |
| `stress-test.js --help` | `node devguard-skill/scripts/stress-test.js --help` | Passou após correção | Exibiu uso do script | Falhava antes em projeto ESM |
| `stress-test.js` | `node devguard-skill/scripts/stress-test.js --url http://127.0.0.1:3000/health --total 10 --concurrency 2 --output reports/stress-test-report.md` | Passou | 10 requests, 0 falhas, HTTP 200 | Útil como probe básico, não substitui performance test |

## Pontos fortes encontrados

- O fluxo força o agente a pensar em etapas antes de editar.
- Os scripts realmente ajudam a descobrir stack, comando de teste e gerar relatórios.
- O `run-tests.py` salvou evidência de falha e de sucesso.
- O smoke test validou o endpoint corrigido, não apenas teste unitário.
- O stress script agregou uma evidência simples de estabilidade HTTP local.
- O README deixa claro que o uso é por contexto/prompt, não por integração nativa.

## Pontos fracos encontrados

- A skill não impõe comportamento se o agente não carregar `SKILL.md`.
- Alguns comandos são contratos de workflow, não comandos executáveis reais.
- Instalar `devguard-skill/` dentro de projetos Node pode afetar ferramentas que varrem todos os arquivos.
- O mapa técnico ainda é heurístico e não entende todas as arquiteturas.
- A revisão de diff depende de o projeto usar Git ou de o agente comparar arquivos manualmente.

## O que era só aparência e foi corrigido

- `stress-test.js` parecia útil, mas quebrava em projetos Node ESM. Corrigido com isolamento CommonJS via `scripts/package.json`.
- O nome `stress-test.js` podia ser descoberto como teste por `node --test` e quebrar a suíte. Corrigido para não falhar sem URL.
- `detect-stack.py` não reconhecia `node:test`, embora o projeto tivesse teste real. Corrigido.
- `/run-smoke-tests` não tinha exemplo mínimo de config no `SKILL.md`. Corrigido.

## O que realmente agrega valor

- O workflow reduz implementação precipitada.
- Os templates criam rastreabilidade leve.
- Os scripts transformam validação em artefatos verificáveis.
- O relatório final separa fatos validados, falhas e limitações.
- A skill é simples o bastante para funcionar em vários agentes por contexto/prompt.

## Limitações reais

- A skill não força uma LLM a obedecer se ela não carregar o `SKILL.md` no contexto.
- A skill funciona por instrução/prompt/contexto, não por mágica.
- A qualidade depende do agente usado.
- Scripts são auxiliares, não substituem validação humana.
- Integrações nativas com agentes ainda precisam ser desenvolvidas, se aplicável.
- O fluxo pode ser pesado para mudanças muito pequenas.
- A instalação dentro do repositório pode interagir com ferramentas de build/teste que varrem todos os arquivos.

## Veredito

Classificação: **Utilizável como skill prática com scripts auxiliares**.

Motivo:

- A DevGuard conseguiu orientar uma tarefa real: mapear projeto, criar spec, planejar, corrigir bug, rodar testes, smoke test, stress test, revisar e gerar relatório.
- Os scripts não são apenas decorativos; eles produziram evidências úteis e encontraram problemas reais.
- Ainda não é "pronta para uso maduro" porque depende de contexto/prompt, não tem integrações nativas e ainda usa heurísticas simples para mapear projetos.
- Está próxima de "pronta para uso público inicial", mas a validação revelou necessidade de documentar melhor interações com test runners e de evoluir os adaptadores.

## Próximos passos recomendados

1. Adicionar exemplos completos de uso real em `examples/node`.
2. Documentar instalação recomendada para projetos com test runners agressivos.
3. Permitir saída JSON nos scripts para CI.
4. Criar adapters opcionais para Claude Code, Codex, Cursor e Gemini CLI.
5. Melhorar descoberta de rotas para Express, FastAPI e Laravel.
6. Adicionar testes automatizados para os próprios scripts da DevGuard.
