---
name: Nao comprimir prompts
description: Nunca comprimir tool prompts, system prompts ou qualquer prompt do RAG -- prompts completos sao melhores para LLMs
type: feedback
---

NAO comprimir, resumir ou reduzir prompts do sistema RAG (tool usage_prompt, static_sections, system prompt).

**Why:** O usuario criou todos os prompts do zero com cuidado. Prompts completos e detalhados produzem melhores resultados com LLMs. Compressao de prompts degrada qualidade.

**How to apply:** Ao implementar mudancas no RAG, nunca tocar em conteudo de prompts para "otimizar tokens". Se o MODERN.md menciona compressao de prompts (2.1, 2.2), pular essas tasks.
