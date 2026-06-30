# Gate de aprovação — regra fixa

Esta skill **nunca** finaliza/exporta um carrossel sem aprovação explícita do
usuário sobre o texto de **todos** os slides + legenda.

Fluxo obrigatório (`assets/exemplo_uso.py` implementa isso):

1. Gerar o rascunho de copy (`montar_copy_slides` + `montar_legenda`).
2. Exibir o rascunho completo — todos os slides, a legenda, e o checklist de
   qualidade (`CHECKLIST_QUALIDADE`) — para o usuário revisar.
3. Aguardar resposta explícita: `sim` (renderiza), `não`/`editar` (volta para
   ajuste de copy, não renderiza).
4. Só depois do "sim": escolher as imagens reais via `BackgroundLibrary` e
   renderizar os PNGs finais via `CarrosselBuilder`.

Em uma sessão do Claude Code, isso significa: depois de montar o rascunho,
**mostrar o texto de cada slide na conversa** e perguntar explicitamente se o
usuário aprova antes de chamar `render_all()`.
