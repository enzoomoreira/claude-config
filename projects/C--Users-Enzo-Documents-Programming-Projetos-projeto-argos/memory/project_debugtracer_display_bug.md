---
name: DebugTracer display bug
description: (RESOLVIDO) Bug no DebugTracer que acumulava tool_results_chars por nome de tool em vez de por chamada individual
type: project
originSessionId: 07da5d27-975c-4044-906e-f54019921d04
---
Bug resolvido em 2026-04-13.

Fix: `tool_results_chars` mudou de `dict[str, int]` para `list[tuple[str, int]]` no `RoundSnapshot`. O `_record_snapshot` no `loop.py` agora faz append de tupla por chamada em vez de acumular no dict por nome.

Arquivos alterados:
- `src/argos/rag/debug.py` -- tipo do campo, format_output, to_dict
- `src/argos/rag/agent/loop.py` -- _record_snapshot
