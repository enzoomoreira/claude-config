# Backlog Entry Template

Use this format for each entry in BACKLOG.md.

## File Structure

```markdown
# Backlog - Problemas Encontrados em Testes Manuais

Data dos testes: YYYY-MM-DD
Scripts de debug: `scripts/debug/`

---

## BUG-001: Titulo descritivo do problema (SEVERIDADE)

**Severidade:** Critica | Media | Baixa | Cosmetica
**Componentes:** `path/to/file.py`, `path/to/other.py`
**Script de teste:** `scripts/debug/debug_nome.py`

### Descricao

Paragrafo explicando o que acontece e por que e um problema.

### Reproducao

```bash
# Comandos exatos para reproduzir
comando1
comando2
# Resultado: descricao do que acontece
```

### Evidencia

Saida real do terminal, stack trace, ou output do debug script.

### Causa raiz

Explicacao tecnica de POR QUE o bug acontece, referenciando linhas de codigo.

Exemplo:
```
manager.py:79-84 filtra existing_ids por company_id,
mas a constraint UNIQUE em models.py:80 e global.
```

### Solucao sugerida

Descricao breve da abordagem de fix, sem implementar.

---

## PERF-001: Titulo do problema de performance

**Severidade:** Media (performance)
**Componentes:** `path/to/file.py`

### Descricao

O que e lento e por que importa.

### Impacto

Numeros concretos: tempo estimado, volume de dados, etc.

### Solucao sugerida

Abordagem para melhorar.

---

## DESIGN-001: Titulo da decisao de design questionavel

**Severidade:** Baixa | Cosmetica
**Componentes:** `path/to/file.py`

### Descricao

O que poderia ser melhor e por que.

### Solucao sugerida

Alternativa proposta.

---

## Testes que Passaram (sem problemas)

| Teste | Resultado |
|---|---|
| Descricao do que foi testado | OK |
| Outro teste que passou | OK |
```

## Severity Guide

| Severidade | Criterio |
|---|---|
| **Critica** | Crash, data loss, data corruption, security, blocks user workflow |
| **Media** | Comportamento incorreto, performance ruim, usabilidade prejudicada |
| **Baixa** | Validacao ausente, inconsistencia menor, edge case raro |
| **Cosmetica** | Formatacao de log, mensagem confusa, naming inconsistente |

## Bug ID Prefixes

| Prefixo | Uso |
|---|---|
| `BUG-XXX` | Bugs funcionais (crashes, comportamento errado, dados incorretos) |
| `PERF-XXX` | Problemas de performance |
| `DESIGN-XXX` | Decisoes de design que merecem reconsideracao |
