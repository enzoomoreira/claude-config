# Configuracao do Ambiente de Desenvolvimento

## Sistema Operacional

- **OS**: Windows 11
- **Shell**: BASH (comandos Unix). A tool `Bash` executa **bash**, NAO PowerShell.
- **Encoding**: UTF-8

## Regras Gerais

### NUNCA usar emojis

Emojis sao proibidos em qualquer codigo, comentario ou output de arquivo. Motivos:
1. Problemas de encoding em terminais Windows
2. Poluicao visual

### NUNCA manter dead code ou backwards compatibility desnecessaria

Regra CRITICA. Ao modificar codigo:

1. **Remova tudo que nao sera mais usado** - variaveis, funcoes, classes, imports, arquivos inteiros
2. **Nada de transicoes suaves** - sem renomear para `_var`, sem comentarios `# deprecated`, sem wrappers/shims/re-exports por compatibilidade
3. **Atualize call sites diretamente** - se mudou, mudou

**Regra de ouro:** Se nao sera executado apos a mudanca, nao deve existir no commit final. Excecao unica: usuario pedir explicitamente.

### Documentacao de Codigo

Type hints sao obrigatorios em TODAS as funcoes. Docstrings apenas quando agregam valor real (API publica, comportamento nao-obvio, raises). Detalhes completos na skill `python-conventions`.

### Pesquisa de Best Practices

Quando nao tiver certeza da abordagem ideal para um problema:
1. Usar o plugin **Context7** para consultar documentacoes atualizadas
2. Pesquisar na internet por best practices
3. Consultar tutoriais e documentacoes oficiais
4. Verificar implementacoes em repositorios open source conhecidos

Usar o plugin **Context7** (`resolve-library-id` -> `query-docs`) para consultar documentacoes atualizadas de bibliotecas.

## Python e UV

### Comandos Permitidos

```powershell
# Executar scripts e codigo
uv run python script.py
uv run python -m modulo

# Ferramentas temporarias (sem instalar permanentemente)
uvx ruff check .
uvx ruff format .
uvx black .
uvx isort .
uvx mypy src/
```

### Comandos PROIBIDOS para o Agent

O agent NAO deve executar comandos de gerenciamento de dependencias:
- `uv pip install` / `uv pip uninstall`
- `uv add` / `uv remove`
- `uv sync` / `uv lock`
- `uv venv`

### Quando Precisar de Novos Pacotes

Se uma mudanca no codigo requer um novo pacote:
1. Implementar o codigo normalmente
2. No final da mensagem, informar claramente:

```
ACAO NECESSARIA: Instalar dependencia
Execute no PowerShell: uv add nome-do-pacote
```

## Arquivos com Restricoes

### pyproject.toml

- PODE editar: `[build-system]`, `[tool.*]`, `[project]` (name, version, description, readme, requires-python)
- NAO PODE editar: `[project].dependencies`

### Arquivos que NAO deve criar/editar

- `requirements.txt`
- `setup.py`
- `setup.cfg`

## Preferencias de Ferramentas

### Usar Tools Nativas do Claude Code

| Tarefa | Usar | NAO usar |
|--------|------|----------|
| Ler arquivos | `Read` tool | `Get-Content`, `cat`, `type` |
| Escrever arquivos | `Write` tool | `Set-Content`, `Out-File`, `>` |
| Editar arquivos | `Edit` tool | comandos sed-like |
| Buscar arquivos | `Glob` tool | `Get-ChildItem -Recurse` |
| Buscar conteudo | `Grep` tool | `Select-String`, `findstr` |

### Quando Usar Bash Tool

Bash tool e aceitavel APENAS para:
- Operacoes git (`git status`, `git commit`, etc)
- Comandos `uv run` e `uvx`
- Executar scripts (`python script.py`)
- Comandos Unix (`ls`, `mkdir`, `rm`, etc)

## Estrutura de Projeto Padrao

```
projeto/
├── src/
│   └── nome_pacote/          # Biblioteca principal (import nome_pacote)
│       ├── __init__.py       # Exports publicos
│       ├── core/             # Modulos centrais
│       └── modulos/          # Funcionalidades especificas
├── scripts/                  # Scripts de automacao
├── notebooks/                # Jupyter notebooks
├── docs/                     # Documentacao
├── data/                     # Dados
│   ├── raw/                  # Dados brutos
│   ├── processed/            # Dados processados
│   └── outputs/              # Outputs gerados
├── logs/                     # Logs de execucao
├── temp/                     # Arquivos temporarios (gitignore)
├── pyproject.toml            # Configuracao do projeto
└── README.md                 # Landing page
```

### Convencoes

- Pacote em `src/nome/` para permitir `import nome` limpo
- Pasta `temp/` sempre no `.gitignore`
- README.md na raiz como landing page do projeto
- Separar dados por tipo: raw, processed, outputs

## Testes

Existem dois contextos de teste com regras diferentes:

### Verificacao ad-hoc (padrao do dia a dia)

Apos implementacoes, fixes ou quando pedido para verificar algo:
- Criar scripts simples em `scripts/` ou rodar comandos interativos
- NAO usar pytest, NAO criar arquivos `test_*.py`
- NAO sugerir "vamos adicionar testes" apos implementar algo

### Suite formal (`/create-tests`)

Quando o usuario invocar `/create-tests` explicitamente:
- Usar pytest com a metodologia da skill `test-methodology`
- Criar/manter arquivos em `tests/` seguindo convencoes da skill
- Rodar com `uv run pytest tests/ -v`

**Regra**: Nunca iniciar testes formais por conta propria. Apenas quando invocado via `/create-tests`.

## Documentacao de Projeto

### Quando documentar

NAO documente proativamente em toda mudanca. Criterios:

1. **Mudanca grande e impactante** - nova feature, mudanca de arquitetura, novo modulo
2. **Algo ja documentado precisa de update** - a realidade do codigo mudou

### Como documentar

- Usar `/docs sync` ou `/docs check <file>` via **Task tool** (subagent isolado)
- NAO documentar inline na sessao de coding (polui contexto e gasta tokens)
- O subagent consulta a secao "Documentation References" no CLAUDE.md do projeto

### Quando NAO documentar

- Mudancas pequenas (fix de 4 linhas, refactor simples, ajuste de config)
- NAO sugerir "vamos atualizar os docs" em toda mudanca
- NAO gastar contexto da sessao principal com tarefas de documentacao

### Workflow de documentacao

- Mudancas grandes -> `/changelog` -> `/docs sync`
- Verificar doc especifico -> `/docs check <file>`
- Review completo -> `/review` -> `/review refine`
- QA manual -> `/qa` (completo) ou `/qa <componente>` (focado)
- Novo projeto -> `/project-setup` para gerar CLAUDE.md do projeto

## Skills

Skills em `.claude/skills/` sao carregadas automaticamente por contexto. Consultar os arquivos `SKILL.md` de cada uma quando necessario.
