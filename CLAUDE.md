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

Esta e uma regra CRITICA. Ao implementar features, refatorar ou modificar codigo:

1. **Remova TUDO que nao sera mais usado** - variaveis, funcoes, classes, imports, arquivos inteiros
2. **NAO renomeie para `_var` ou `_funcao_antiga`** - delete completamente
3. **NAO adicione comentarios `# deprecated` ou `# TODO: remover`** - remova agora
4. **NAO mantenha re-exports "por compatibilidade"** - se mudou, mudou
5. **NAO crie wrappers ou shims para codigo antigo** - atualize os call sites diretamente
6. **NAO deixe parametros nao utilizados** - remova da assinatura
7. **NAO mantenha branches condicionais para logica removida** - delete o branch inteiro

**Regra de ouro:** Se uma linha de codigo nao sera executada apos a mudanca, ela NAO deve existir no commit final.

**Excecao UNICA:** Se o usuario EXPLICITAMENTE pedir para manter compatibilidade, ai sim. Caso contrario, assuma que deve limpar tudo.

### Documentacao de Codigo

Type hints sao obrigatorios em TODAS as funcoes. Docstrings apenas quando agregam valor real (API publica, comportamento nao-obvio, raises). Detalhes completos na skill `python-conventions`.

### Pesquisa de Best Practices

Quando nao tiver certeza da abordagem ideal para um problema:
1. Usar o plugin **Context7** para consultar documentacoes atualizadas
2. Pesquisar na internet por best practices
3. Consultar tutoriais e documentacoes oficiais
4. Verificar implementacoes em repositorios open source conhecidos

#### Plugin Context7

O Context7 fornece documentacoes otimizadas para LLMs de diversas bibliotecas. Use livremente:

```
# Encontrar ID de uma biblioteca
resolve-library-id(libraryName="fastapi", query="como criar rotas")

# Buscar documentacao especifica
query-docs(libraryId="/tiangolo/fastapi", query="middleware authentication")
```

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

**NAO usar pytest ou frameworks de teste automatizado.**

O usuario testa manualmente com scripts ad-hoc. Portanto:
- NAO rodar `pytest`, `uv run pytest`, `uvx pytest` ou similares
- NAO criar arquivos `test_*.py` ou `*_test.py`
- NAO criar pasta `tests/`
- NAO sugerir "vamos adicionar testes" apos implementar algo

Se precisar verificar que o codigo funciona, criar um script simples em `scripts/` ou rodar comandos interativos.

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
- Review completo -> `/review-changes` -> `/review-refine`
- QA manual -> `/qa` (completo) ou `/qa <componente>` (focado)
- Novo projeto -> `/project-setup` para gerar CLAUDE.md do projeto

## Skills Disponiveis

Skills sao carregadas automaticamente quando o contexto e relevante:

- **python-conventions**: Code style, naming, docstrings, type hints, Ruff config
- **commit-standards**: Padroes de commit (Conventional Commits)
- **code-review**: Metodologia completa de code review
- **review-validation**: Validacao de findings com research (context7, docs oficiais)
- **documentation**: Sincronizacao e verificacao de docs contra codigo
- **manual-testing**: Metodologia de QA manual (testes, debug scripts, BACKLOG.md)
- **project-setup**: Estrutura e conteudo do CLAUDE.md por projeto (invocar com /project-setup)
- **other-languages**: Convencoes para Go e Vue 3
