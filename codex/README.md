# Configuração pessoal do Codex

Estes arquivos são modelos para instalação manual. O bootstrap e o Stow deixam
o diretório privado do Codex intacto.

1. Confira se o seletor do cliente oferece GPT-6.3 Astra com esforço Ultra.
   A CLI instalada e a versão incluída no aplicativo podem oferecer catálogos
   diferentes. Na CLI, confira também `codex debug models`.
2. Faça uma cópia privada dos arquivos que pretende alterar. Mescle os campos
   de [config.example.toml](config.example.toml) em `~/.codex/config.toml`,
   mantendo as chaves da raiz antes das tabelas. Reutilize tabelas existentes.
3. Mescle [AGENTS.md.example](AGENTS.md.example) em `~/.codex/AGENTS.md`.
   Copie os três arquivos de [agents](agents) para `~/.codex/agents/`.
   A thread principal coordena. Os filhos herdam os padrões de modelo e esforço.
   A orientação de leitura de Arquiteto e Revisor depende da conduta dos agentes.
   A sessão principal define a sandbox de todos.
4. Para usar o Context7, instale a CLI via `npx` e configure o servidor MCP
   separadamente se quiser esse canal. Copie [skills/context7-mcp](skills/context7-mcp)
   para `~/.codex/skills/context7-mcp`. Se existir uma cópia compartilhada em
   `~/.agents/skills`, ajuste e descomente a regra do exemplo com o caminho
   absoluto dessa cópia. Só a skill local deve atender a pedidos explícitos de MCP.
5. Execute `codex app-server --strict-config --print-startup-config >/dev/null`.
   Abra um chat local novo e confira o seletor. Para testar a delegação, peça
   ao Orquestrador que chame o Arquiteto para explicar um teste sem editar.

Em `codex exec --ephemeral`, a herança completa pode falhar com
`no rollout found`. Para delegar nesse modo, forneça o contexto necessário
na tarefa e use `fork_turns="none"`. Confirme o retorno do agente mesmo se o
processo terminar com código zero.

Para desfazer, restaure apenas os arquivos alterados a partir da cópia privada
e retire os arquivos criados por esta instalação. Preserve edições posteriores.
Mantenha credenciais, conexões, permissões, histórico e backups fora do Git.
