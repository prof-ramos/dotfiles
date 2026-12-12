---
name: context7-mcp
description: Consulte documentação via MCP do Context7 somente quando o usuário pedir esse canal ou esta skill explicitamente.
---

# Context7 via MCP

Use o servidor Context7 solicitado pelo usuário. Se ele não fornecer um ID no formato `/org/projeto`, resolva-o com `resolve-library-id` usando o nome oficial e a pergunta técnica. Confirme se o resultado corresponde ao projeto.

Use `query-docs` com o ID e uma pergunta específica por conceito. Para versões fixadas, siga o esquema da ferramenta disponível e identifique a versão efetivamente retornada. Limite a consulta a três chamadas no total e omita segredos e dados privados. Fundamente a resposta nos resultados e informe eventuais lacunas. Se o MCP estiver indisponível, explique a falha e respeite a escolha de canal do usuário.
