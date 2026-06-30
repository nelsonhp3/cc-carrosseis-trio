# Regras de tom — fixas, não negociáveis nesta conta

Estas regras vieram de correções explícitas do usuário e valem para **todo** carrossel
gerado por esta skill, sem exceção, mesmo que uma referência de copy externa (ex: um
exemplo colado pelo usuário) use emoji ou tom diferente — a referência externa serve
para a **estrutura/profundidade do argumento**, nunca para sobrescrever estas regras.

1. **Nunca emoji.** Em nenhum slide, legenda, hashtag ou CTA.
2. **Nunca vermelho.** Paleta fixa: branco, azul (#0080ff / #0050cc) e dourado (#c9a227).
3. **Nunca tom provocativo ou que aponte falha** da empresa citada na reportagem.
   Teste rápido antes de aprovar qualquer copy: *"se eu fosse a empresa citada,
   eu aceitaria uma collab com o que está escrito?"* Se a resposta for não, reescrever.
4. **Sempre parceiro, nunca vendedor.** Nada de falar preço, plano ou implementação
   no corpo do carrossel. Falar de visibilidade, reconhecimento, case, parceria.
5. **Sempre citar a fonte** da reportagem original (nome do veículo + ano) em pelo
   menos um slide e na legenda.
6. **Sem espaço morto.** Toda área sem texto/imagem recebe um elemento gráfico de
   apoio (padrão de pixels da marca, ícone, ou imagem real) — nunca fica em branco
   sem intenção.
7. **Sem placeholder de texto no lugar de imagem.** `[CC LOGO]`, `[Nome-Do-Arquivo.png]`
   etc. são proibidos. Se a imagem real não estiver disponível na pasta de fundos,
   a renderização deve falhar com um erro explícito pedindo a imagem — nunca
   silenciosamente substituir por texto.
