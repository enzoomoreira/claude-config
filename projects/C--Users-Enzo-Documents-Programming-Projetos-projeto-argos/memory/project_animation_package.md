---
name: Animation package architecture
description: Frontend animations centralized in src/animations/ with tokens, useCollapse, useAnimatedSize
type: project
---

Animation package criado em `frontend/src/animations/` como building block central do frontend.

**Why:** Animacoes estavam fragmentadas (150+ CSS transitions hardcoded em 50+ arquivos, 5 componentes duplicando o padrao grid-collapse, 2 easings custom definidos inline). Score atual: ~6.5/10.

**How to apply:**
- Importar tokens e composables de `@/animations` (nunca hardcodar duracoes/easings)
- `useCollapse(expanded, { opacity, duration, easing })` para qualquer collapse com grid-template-rows
- `useAnimatedSize(source, { axis, duration, easing })` para resize dinamico via WAAPI
- CSS tokens em `:root` no main.css (`--duration-fast/normal/slow/emphasis`, `--ease-spring/bounce`)
- Inkbar ja migrado para usar CSS tokens
- Composables em `src/composables/` sao para logica nao-animacao (useInkbar, useAutoScroll, useTextareaAutoResize)
