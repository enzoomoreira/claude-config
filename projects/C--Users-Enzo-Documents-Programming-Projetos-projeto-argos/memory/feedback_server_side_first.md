---
name: Server-side first philosophy
description: Frontend deve fazer minimo de processamento, logica e agregacao no backend
type: feedback
originSessionId: 4a12e620-2a7f-4eda-9347-7f61ce667ecd
---
O site inteiro segue filosofia "Server Side First" -- o minimo de processamento que puder ser no frontend, melhor.

**Why:** Preferencia arquitetural do user para manter frontend leve e logica centralizada no backend.

**How to apply:** Ao implementar features que envolvem frontend + backend, preferir que agregacoes, filtros, ordenacoes e transformacoes de dados sejam feitas no backend (endpoints dedicados) ao inves de processar no frontend. Frontend deve consumir dados ja prontos para display.
