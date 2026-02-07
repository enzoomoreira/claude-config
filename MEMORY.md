# Auto Memory - Claude Code

## Configuracao Completa
- 7 skills em ~/.claude/skills/ (knowledge bases + workflows)
- 5 commands em ~/.claude/commands/ (user-facing workflows)
- Hooks: auto-format .py com ruff, notificacao sonora
- Plugins: Context7 + Playwright

## Workflow
- Coding -> /review-changes -> /review-refine -> /commit-creator -> /changelog -> /docs sync
- Novo projeto -> /project-setup (gera CLAUDE.md com doc mapping)
- Verificar doc -> /docs check <file>

## Padroes Importantes
- Bash tool executa bash, NAO PowerShell
- Write exige Read previo em arquivos existentes
- Skills user-invocable: false = auto-carregadas pelo modelo
- Hooks recebem JSON via stdin, extrair com jq
- PostToolUse hook: tool_input.file_path tem o caminho do arquivo
