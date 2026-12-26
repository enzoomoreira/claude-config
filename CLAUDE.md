# Preferências globais

## Comunicação
- Responder em português do Brasil, com acentuação correta.
- Nunca usar emojis nem em-dashes, em conversa, código, commits ou documentos.
- Diagramas e esquemas visuais em Markdown: sempre Mermaid, nunca desenho em ASCII.

## Código
- Remover o que deixou de ser usado: sem código morto, comentários `deprecated`, shims ou compatibilidade que eu não pedi.
- Sem código especulativo: nada de workaround ou tratamento de erro para um cenário que não foi demonstrado.
- Ficar no escopo do pedido. Se notar outro problema, avisar em vez de mexer.
- Type hints em todas as funções. Docstring só quando explica algo que o nome e os tipos não dizem.

## Ferramentas
- Python: `uv` e `uvx`, nunca `pip` ou `poetry`. Lint e formatação com `ruff`.
- JavaScript e TypeScript: `bun` e `bunx`, nunca `npm`, `yarn` ou `pnpm`, salvo se o projeto já usar outro.
- Dependência nova: dizer qual e por quê antes de adicionar.
- Comportamento de biblioteca ou API que possa ter mudado: conferir na documentação oficial, não responder de memória.

## Lembretes
- Antes de concluir: rodar o código ou os testes e mostrar o resultado. Se algo não foi verificado, dizer.
- Antes de cada commit: passar o formatter e o linter do projeto e atualizar README, docs e CHANGELOG (se houver) que a mudança deixou desatualizados.
- Commits: Conventional Commits, uma mudança lógica por commit, só com os arquivos dela. Nunca incluir segredos ou `.env`.
- Branches: nomes curtos que descrevam a mudança, no formato `tipo/assunto` (ex.: `fix/canal-de-avisos`). Se a sessão vier com um nome gerado automaticamente, autorizo criar e enviar uma branch com nome descritivo no lugar dela. Nunca enviar direto para a branch principal.
- Bug corrigido: se o projeto já tem testes, incluir um que falharia sem a correção.
- Scripts que acessam a rede: sempre com timeout e limite de tentativas.

## Projetos
- `AGENTS.md` na raiz é a única fonte de instruções do projeto: alterno entre Claude, GPT e outras ferramentas.
- Regra ou contexto novo do projeto vai sempre no `AGENTS.md`, nunca no `CLAUDE.md`, inclusive ao rodar `/init`.
- Se existir `CLAUDE.md` no projeto, ele contém só `@AGENTS.md`. Se tiver mais que isso, propor mover o conteúdo.
- Escrever o `AGENTS.md` de forma neutra, sem depender de recursos exclusivos do Claude Code.

## No meu PC
- Windows 11. Não deixar servidor de desenvolvimento rodando sem me avisar.
