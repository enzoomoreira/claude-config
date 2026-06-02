---
name: handoff
description: Methodology for generating HANDOFF.md session-continuity documents -- structure, quality criteria, and resume prompt format
user-invocable: false
---

## What I do

Define the structure and quality bar for handoff documents that allow a fresh agent to resume work without reading the full session transcript.

## HANDOFF.md structure

```markdown
# Handoff: <topic>

**Data**: YYYY-MM-DD
**Ultimo commit verificado**: `<sha>` -- <subject>

## Concluido nesta sessao

- Fase N: <o que foi feito> -- verificado por <output de teste/script>
- ...

## Estado atual

**Testes**: X passing, Y failing
**Mudancas nao commitadas**: <nenhuma | lista de arquivos>

## Questoes em aberto

- <questao> -- <contexto / o que esta bloqueando>

## Decisoes tomadas

- <decisao> -- <racional> (inclui o POR QUE, nao apenas o que)

## Proximos passos

1. <acao especifica> -- <criterio de sucesso>
2. ...

## Prompt de retomada

Cole isso numa sessao nova do Claude Code para continuar:

---
<prompt autocontido com: contexto do projeto, ultimo estado verificado, proximo passo imediato, restricoes-chave>
---
```

## Criterios de qualidade

**Secao "Concluido"**: cada entrada deve nomear o metodo de verificacao (contagem de testes, output de script, verificacao manual). "Deve funcionar" nao e verificacao.

**Secao "Decisoes"**: a parte mais valiosa. Inclua o POR QUE -- restricoes, trade-offs, coisas descobertas. Sao as informacoes que um agente novo nao consegue reconstruir so com `git log`.

**Prompt de retomada**: deve ser autocontido. Teste mentalmente: um agente novo poderia ler apenas este prompt e comecar a trabalhar sem precisar perguntar nada? Se nao, adicione mais contexto.

**Tamanho**: alvo de 80-120 linhas. Se passar de 150, corte -- um handoff inchado e mais dificil de usar do que um focado.

## Anti-padroes

- Listar nomes de arquivo sem dizer o que mudou ou por que
- Copiar mensagens de commit literalmente (o agente pode ler `git log`)
- Deixar secoes com placeholder ("TBD", "ver acima")
- Prompt de retomada que referencia "a sessao" ou "como discutido"
- Omitir o SHA do ultimo commit verificado (critico para saber de onde partir)
