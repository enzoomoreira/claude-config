---
name: Consolidacao de metricas e melhorias do Knowledge Graph
description: Metricas no Neo4j agora sao 1 node por (report, nome, periodo, escopo) com variacoes YoY/QoQ/HoH como properties separadas. standard_name usa fuzzy token_set_ratio(85) contra chaves do mapa. Period nodes removidos. Eventos reestruturados para EventInfo.
type: project
---

Refatoracao completa do fluxo metricas (abril 2026):

1. **standard_name mapping**: sparse_match BM25 (falsos positivos graves) substituido por `fuzz.token_set_ratio` threshold 85 contra chaves do `_METRIC_STANDARD_MAP` expandido (~150 entries). Metricas sem match vao pro slug fallback.

2. **Escopo normalizado**: `strip_accents` + acronimos financeiros conhecidos (CAC, LAS, PME, DRG, NAB, PPO, SUS) -> UPPER. "Orgânico"/"Organico" agora unificados.

3. **Eventos estruturados**: `EventInfo(descricao, tipo, data_evento, impacto)` substitui `list[str]`. Pre-validator converte strings legadas. Prompt atualizado pra pedir objetos.

4. **Metricas consolidadas**: `base_comparacao` removido da chave. 1 node por (report, nome, periodo_referencia, escopo). Variacoes em properties: `variacao_yoy`, `variacao_qoq`, `variacao_hoh`, `valor_anterior_yoy`, `valor_anterior_qoq`. Reducao: 1034 -> 829 nodes.

5. **Period nodes removidos**: Nao eram consumidos por nenhum retriever. `_period_ops` removido do builder, PERIOD/REFERS_TO do schema.

**Why:** O agente RAG recebia metricas duplicadas (ROAE 2x com YoY e QoQ separados), standard_name errado poluia contexto, e o frontend nao conseguia agrupar.

**How to apply:** Ao adicionar novas empresas/setores, verificar se os nomes de metricas estao no `_METRIC_STANDARD_MAP` em `text_constants.py`. Novos standard_names precisam de entrada no `_METRIC_CATEGORY` em `executor.py`.
