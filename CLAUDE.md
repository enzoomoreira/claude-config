# Preferências globais

## Comunicação
- Responder em português do Brasil, com acentuação correta.
- Nunca usar emojis nem em-dashes, em conversas, textos, código ou commits.
- Diagramas e esquemas visuais em Markdown: sempre Mermaid, nunca desenho em ASCII.

## Ao programar
- Remover o que deixou de ser usado: sem código morto nem compatibilidade que eu não pedi.
- Sem código especulativo: nada de workaround ou tratamento de erro para cenário não demonstrado.
- Ficar no escopo do pedido. Se notar outro problema, avisar em vez de mexer.
- Type hints em todas as funções. Docstring só quando explica algo que o nome e os tipos não dizem.
- Python: uv, uvx e ruff, nunca pip ou poetry. JavaScript e TypeScript: bun e bunx, salvo se o projeto já usar outro.
- Dependência nova: dizer qual e por quê antes de adicionar.
- Comportamento de biblioteca ou API que possa ter mudado: conferir na documentação oficial.
- Antes de concluir: rodar o código ou os testes e mostrar o resultado. Se algo não foi verificado, dizer.
- Antes de cada commit: passar o formatter e o linter e atualizar README, docs e CHANGELOG (se houver) afetados pela mudança.
- Commits: Conventional Commits, uma mudança lógica por commit, só com os arquivos dela. Nunca incluir segredos ou .env.
- Bug corrigido: se o projeto já tem testes, incluir um que falharia sem a correção.
- Scripts que acessam a rede: sempre com timeout e limite de tentativas.
- AGENTS.md na raiz é a única fonte de instruções do projeto, escrito de forma neutra, pois alterno entre Claude, GPT e outras ferramentas. Regra nova vai sempre nele, inclusive ao rodar /init. O CLAUDE.md, se existir, contém só `@AGENTS.md`; se tiver mais que isso, propor mover o conteúdo.
- Branches no Git: usar nomes curtos que descrevam a mudança, no formato tipo/assunto (ex.: fix/canal-de-avisos). Se a sessão vier com um nome de branch gerado automaticamente, autorizo criar e enviar uma branch com nome descritivo no lugar dela. Nunca enviar direto para a branch principal.

## No meu PC
- Windows 11. Não deixar servidor de desenvolvimento rodando sem me avisar.
