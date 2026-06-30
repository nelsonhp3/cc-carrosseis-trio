# LinkedIn Thought Leadership — Régua Editorial

Formato de **liderança de pensamento**: artigos que constroem a autoridade de Guilherme Valente
como referência em inovação na construção. **Não é propaganda.** A diferença é estrutural —
um artigo de autoridade vive de tese, evidência e nuance; um post de venda vive de gancho e CTA.
São coisas distintas e esta régua é a do artigo.

## O que entrega

```
1. ARTIGO          → LinkedIn Articles, ~800-1300 palavras, bem fundamentado
2. RESUMO DE FEED  → ~250-320 palavras, gancho intelectual que puxa para o artigo
```

Ambos na voz do founder como PENSADOR do setor — a CC aparece só como bio-credencial de 1 linha
ao final, nunca no corpo.

## Postura editorial (escolhida conforme o tema do dia)

| Postura | Quando usar |
|---|---|
| **Tese provocativa** | há um consenso preguiçoso para desafiar; ponto de vista contraintuitivo |
| **Análise/decodificação** | uma notícia/tendência precisa ser explicada por baixo da manchete |
| **Ensaio reflexivo** | tema amplo que pede perspectiva histórica e visão de futuro |

A skill (ou o Gemini) escolhe a postura e justifica em 1 frase. Pode ser forçada com `--posture`.

## Regras de autoridade (o oposto de propaganda)

- **Sem pitch.** Não citar a Construção Conectada no corpo. Só bio-credencial final de 1 frase.
- **Tese clara + evidência:** dados de mercado, comparação com outras indústrias (manufatura,
  automotivo), exemplos concretos. Nunca inventar número; atribuir genericamente quando usar.
- **Contra-argumento honesto e respondido** — nuance é o que separa autoridade de opinião barata.
- **Conclusão que faz pensar** (pergunta/provocação intelectual), não CTA de venda.
- **Vocabulário de consultoria premium**, sem clichê de "transformação digital" nem terror.
- Primeira pessoa, tom de quem escreve há anos sobre o tema.

## Estrutura recomendada do artigo

1. Título forte (1ª linha) — uma afirmação ou pergunta que vale o clique intelectual.
2. Abertura ancorada no tema/notícia do dia.
3. A tese, explicitada cedo.
4. Desenvolvimento com 2-3 blocos de evidência/raciocínio.
5. Um contra-argumento legítimo, respondido com honestidade.
6. Fechamento que provoca reflexão.
7. Bio-credencial discreta (1 frase).

## Resumo de feed

Não entrega a conclusão. Gancho intelectual na 1ª linha, 2-4 parágrafos curtos, e convite:
"Escrevi sobre isso no artigo completo — link nos comentários." + 3-5 hashtags do setor.

## Pipeline (Claude Code)

```bash
export GEMINI_API_KEY="sua-chave"      # NUNCA hardcode; rotacione se exposta
# tema vindo da busca web do agente, ou --suggest para o Gemini sugerir:
python3 assets/linkedin_article.py --topic "tema/notícia do dia" --out-dir ./artigo
python3 assets/linkedin_article.py --suggest --out-dir ./artigo
# saída: artigo.txt + resumo_feed.txt (texto puro, copiar e colar)
```

## Relação com as outras peças

- O **carrossel Ideia-News** e este **artigo** compartilham a mesma matéria-prima (assuntos do
  dia) mas com profundidades opostas: o carrossel é opinião rápida e escaneável; o artigo é
  argumentação de fôlego. Pode-se derivar um do outro.
- O **checklist B2B** (`references/checklist-b2b.md`) governa os carrosséis (5 atos, CTA, escaneável).
  O artigo NÃO segue aquele checklist — segue esta régua editorial.
