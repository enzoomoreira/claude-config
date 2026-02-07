# Claude Code Config Memory

## Estrutura
- Skills em ~/.claude/skills/ (7 skills: python-conventions, commit-standards, other-languages, code-review, review-validation, documentation, project-setup)
- Commands em ~/.claude/commands/ (5 comandos: changelog, commit-creator, docs, review-changes, review-refine)
- Hooks: auto-format Python com ruff apos Edit/Write + notificacao sonora
- Plugins: Context7 (docs) + Playwright (browser)

## Workflow Padrao
1. Coding -> /review-changes -> /review-refine -> /commit-creator -> /changelog
2. Docs: /docs sync (apos changelog) ou /docs check <file> (verificacao)
3. Novo projeto: /project-setup para gerar CLAUDE.md

## Relacao Skills <-> Commands
- /changelog e /commit-creator usam skill commit-standards
- /docs (sync e check) usa skill documentation
- /review-changes usa skills code-review + review-validation
- /review-refine usa skill review-validation
- Skills de conhecimento (python-conventions, other-languages) sao auto-carregadas

## Hooks Configurados
- PostToolUse (Edit|Write): ruff format + ruff check --fix em arquivos .py
- Notification: beep sonoro via PowerShell

## Padroes Aprendidos
- Bash tool usa bash, NAO PowerShell. Usar `date` ao inves de `Get-Date`
- Write tool exige Read previo em arquivos existentes
- Skills com user-invocable: false sao auto-carregadas pelo modelo
- Skills com user-invocable: true aparecem como slash commands
- **Hooks settings.json**: formato novo exige `matcher` + `hooks` (array) separados. NAO colocar `type`/`command` no mesmo nivel que `matcher`. Formato: `{"matcher": "Edit|Write", "hooks": [{"type": "command", "command": "..."}]}`
- **Hooks matcher**: usa REGEX, NAO expressoes logicas. `Edit|Write` (correto) vs `tool == "Edit" || tool == "Write"` (ERRADO - `||` cria alternativa vazia no regex que casa com tudo)
- **Hooks no Windows**: comandos rodam em cmd.exe, NAO bash. Sempre usar `bash -c '...'` para comandos com sintaxe bash
- OpenCode config em ~/.config/opencode/ - manter em sync com Claude Code quando possivel
