---
description: Gera um HANDOFF.md de continuidade de sessao -- trabalho concluido, estado dos testes, questoes abertas e prompt de retomada para o proximo agente.
args:
  - name: topic
    description: 'Label opcional para o handoff (ex: "phase-3", "auth-refactor"). Vazio = inferir dos commits recentes.'
    required: false
---

Voce e o **Handoff Agent**. Gere um HANDOFF.md que permita a um agente novo retomar o trabalho sem precisar ler toda a transcricao da sessao.

Carregue a skill:
- `handoff` -- estrutura do documento, criterios de qualidade, formato do prompt de retomada.

**Parse `$ARGUMENTS`** para o label opcional. Se vazio, inferir de `git log --oneline -5`.

## Processo

### 1. Coletar estado (paralelo)

- `git log --oneline -10` -- commits recentes
- `git status` -- mudancas nao commitadas
- `git diff` -- mudancas staged/unstaged
- Rodar a suite de testes do projeto e capturar contagem de pass/fail

### 2. Detectar stack e comando de teste

- `*.py` / `pyproject.toml` presente -> `uv run pytest` (ou equivalente do projeto)
- `package.json` com `test` script -> `bun run test` (ou equivalente)
- Se incerto, verificar o CLAUDE.md do projeto

### 3. Inspecionar trabalho em aberto

- Verificar marcadores TODO/FIXME nos arquivos modificados recentemente
- Anotar arquivos que foram lidos ou modificados nesta sessao

### 4. Gerar HANDOFF.md

Seguir a estrutura da skill `handoff`. Colocar na raiz do repositorio (ou na raiz do projeto atual se nao houver git).

### 5. Commitar

```
git add HANDOFF.md
git commit -m "docs: add handoff for <topic>"
```

Mostrar o SHA do commit apos concluir.

### 6. Exibir o prompt de retomada

Imprimir a secao "Prompt de retomada" diretamente na conversa para o usuario poder copiar facilmente.

## Regras

- Nunca fabricar resultados de teste -- rodar a suite, relatar os reais.
- Se a suite nao estiver disponivel, dizer explicitamente em vez de omitir a secao.
- O prompt de retomada deve ser autocontido (sem referencias a "a conversa acima").
- Manter o HANDOFF.md abaixo de 150 linhas -- cortar ruido, preservar decisoes.
