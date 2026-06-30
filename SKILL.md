---
name: cc-carrosseis-trio
description: >
  Produz um LOTE COMPLETO de 3 carrosséis prontos para postagem da Construção Conectada
  (CC / GVC Aeco), cada um com SOP integral (Decisor → Designer → Analista de Redes).
  Use esta skill SEMPRE que o usuário pedir um lote/conjunto de carrosséis, "3 carrosséis",
  "trio de posts", "carrosséis para postar", "pacote de carrosséis", "carrosséis da semana/mês",
  ou pedir para "criar carrosséis para postagem" sem especificar quantidade. Triggers incluem:
  "crie 3 carrosséis", "faça um lote de carrosséis", "carrosséis prontos para postar",
  "monte o trio de posts", "preciso de carrosséis para o Instagram da CC", "gere a leva de
  carrosséis". Cada carrossel sai com: estratégia para o decisor (gatilho psicológico + por que
  funciona), diretrizes slide a slide para o designer, e bloco de publicação para o analista
  (trilha sonora, legenda completa pronta e hashtags). Também gera ARTIGO DE LINKEDIN
  de liderança de pensamento (artigo fundamentado + resumo de feed), na voz do founder como
  referência em inovação — sem propaganda. Triggers extras: "artigo de linkedin", "thought
  leadership", "escrever um artigo", "comentar a notícia do dia com profundidade".
  Carrosséis passam pela régua B2B (checklist de 16 pontos); o artigo segue régua editorial própria. Mantém o posicionamento de parceria
  estratégica da CC — sem terror, sem urgência artificial, sem vermelho/alarme.
---

# CC Carrosséis Trio — SOP de Produção, Render e Publicação

## O que esta skill faz

Entrega um **lote de 3 carrosséis prontos para postagem** da Construção Conectada,
em DUAS entregas acopladas:

1. **SOP de 3 camadas** (texto) — o **porquê** (estratégia/Decisor), o **como** (design/Designer)
   e o **onde** (distribuição/Analista de Redes).
2. **Os 15 PNGs renderizados** (3 carrosséis × 5 slides), 1080×1350, no padrão visual GVC,
   gerados pelo render-engine Pillow desta skill — **não é opcional**: a skill sempre produz
   as imagens finais, não apenas o roteiro. **Cada carrossel DEVE conter pelo menos 1 slide com
   um screenshot real da plataforma CC** (prova de produto), escolhido pela skill conforme o eixo.

Cada carrossel é autossuficiente: estratégia + briefing visual slide a slide + legenda pronta
+ os 5 arquivos de imagem prontos para subir no Instagram.

## Formatos de entrega

A skill produz três formatos a partir do mesmo núcleo de conteúdo:

```
1. CARROSSEL INSTAGRAM  → 5 PNGs 1080×1350 (formato principal, sempre)
2. IDEIA-NEWS           → carrossel de opinião do founder (ver references/ideia-news.md)
3. ARTIGO LINKEDIN      → liderança de pensamento: artigo fundamentado + resumo de feed
                          (assets/linkedin_article.py — ver abaixo)
```

### Artigo de LinkedIn (liderança de pensamento, NÃO propaganda)

Gera dois textos copiar-e-colar: um **artigo** fundamentado (~800-1300 palavras) que constrói a
autoridade de Guilherme Valente como referência em inovação na construção, e um **resumo de feed**
(~250 palavras) que puxa para o artigo. Ancorado nas notícias/temas do dia. A postura editorial
(tese provocativa / análise / ensaio) é escolhida conforme o tema. **Não faz pitch da CC** — ela
aparece só como bio-credencial de 1 linha ao final. Régua em `references/linkedin-thought-leadership.md`.
Roda no Claude Code:

```bash
export GEMINI_API_KEY="sua-chave"      # NUNCA hardcode; rotacione se exposta
# tema vindo da busca web do agente, ou --suggest para o Gemini sugerir:
python3 assets/linkedin_article.py --topic "tema/notícia do dia" --out-dir ./artigo
python3 assets/linkedin_article.py --suggest --out-dir ./artigo
```

## Régua de qualidade por formato

- **Carrosséis** (incl. Ideia-News): checklist B2B C-level de 16 pontos em
  `references/checklist-b2b.md` — storytelling de 5 atos, vocabulário de conselho, escaneabilidade
  (≤ ~20 palavras/slide), CTA estratégico, teste de dark-social. O engine avisa quando um slide
  passa do limite de palavras.
- **Artigo de LinkedIn**: régua editorial de liderança de pensamento em
  `references/linkedin-thought-leadership.md` — tese + evidência + contra-argumento + conclusão
  que faz pensar. **Não** segue o checklist de carrossel e **não** faz propaganda.

Em comum a todos: tom de parceria estratégica, sem terror, sem urgência artificial, sem alarme.

## Fundos estratégicos (capa e slides de impacto)

A skill cria **planos de fundo visuais e estratégicos**, não decorativos. Um módulo de direção
de arte (`assets/background_director.py`) decide, por eixo, o conceito de fundo e gera o **prompt
de imagem 3D realista** (obra, pessoas, render) em **contraste com o modelo BIM** — encenando a
ponte "tenho um modelo em BIM… e agora?". Em Claude Code, gere a imagem com um gerador conectado
(FLUX/Nano Banana/SDXL via MCP) e o engine a compõe com tratamento cinematográfico de marca.
Sem gerador, o engine usa um fundo geométrico rico (skyline wireframe + vinheta). Ver
`references/fundos-estrategicos.md`.

Se a skill `cc-campaign-creator` estiver disponível, leia `references/cc-brand.md` e
`references/cc-campaigns.md` dela para paletas e falácias-âncora. Caso contrário, use
`references/sop-template.md` e `references/temas-carrossel.md` desta skill.

---

## Estrutura obrigatória — cada um dos 3 carrosséis

Todo carrossel do lote segue exatamente esta estrutura de 3 camadas:

### 🧠 1. Para o Decisor (Estratégia)
- **Gatilho psicológico** — qual emoção/necessidade ativa (controle, status, antecipação, governança)
- **Por que funciona** — 2–4 frases ligando o gatilho ao worldview do C-level alvo

### 🎨 2. Para o Editor/Designer (Diretrizes Visuais)
- **Estética geral** — vibe, fundo, tipografia, paleta (sempre dentro do guarda-chuva CC)
- **Slide 1 (Capa)** — frase-âncora (falácia verdadeira), tratamento visual, destaque de cor
- **Slide 2** — desenvolvimento/contraste
- **Slide 3** — prova ou conceito visual (integração, gráfico, conexão de dados)
- **Slide 4** — mockup real do produto CC (tela/dashboard/tablet) — sempre presente
- **Slide 5 (CTA)** — imagem de fechamento + botão desenhado no slide

### 📲 3. Para o Analista de Redes Sociais (Publicação)
- **Trilha sonora** — estilo de áudio + observação de volume
- **Legenda (copy do post)** — texto completo pronto para colar, com emojis pontuais
- **Hashtags** — 6–8 tags, terminando sempre em #ConstruçãoConectada

---

## Fluxo de produção

### 1. Definir o eixo dos 3 carrosséis

A partir do modelo de **3 vieses**, cada pacote cobre ângulos complementares:

```
Carrossel 1 → IDEIA-NEWS     (opinião do founder sobre os 3 assuntos em alta — ver references/ideia-news.md)
Carrossel 2 → PILAR DE VALOR (governança | prazo | captação/ESG — com mockup real obrigatório)
Carrossel 3 → LIVRE          (3º ângulo complementar à escolha da skill, do banco de temas)
```

O Ideia-News é peça de opinião (usa fotos do founder, dispensa mockup). O carrossel de pilar
exige screenshot real. O terceiro a skill escolhe para dar abrangência comercial ao pacote.

Modelo alternativo (3 pilares de produto, sem Ideia-News) continua válido quando o usuário pedir:
```
1 → GOVERNANÇA/FINANCEIRO    2 → EFICIÊNCIA/PRAZO    3 → CAPTAÇÃO/ESG
```

Se o usuário pedir outros eixos, escolha 3 temas complementares em `references/temas-carrossel.md`.
Nunca entregue 3 carrosséis com o mesmo gatilho.

### 2. Mapear persona e plano por carrossel

| Carrossel | Persona-alvo | Plano CC | Gatilho |
|---|---|---|---|
| Governança/Financeiro | CFO / Sócio incorporadora | Domus / Nexus | Medo da perda + controle |
| Eficiência/Prazo | Dono de construtora / Diretor de obras | Vital / Domus | Quebra de paradigma + antecipação |
| Captação/ESG | C-level incorporadora grande | Nexus | Status + acesso a capital |

### 3. Escrever cada camada seguindo o template

Use `references/sop-template.md` como molde literal. Preencha as 3 camadas de cada carrossel.
A camada do analista deve sair com a **legenda 100% pronta para colar** — sem placeholders.

### 4. Renderizar os 15 slides (OBRIGATÓRIO)

Depois de escrever as 3 camadas, **monte o spec JSON do lote e rode o render-engine** para
gerar de fato as imagens. A entrega só está completa com os 15 PNGs.

```bash
# 1. Copie a skill para área gravável (o diretório da skill é read-only)
cp -r /mnt/skills/user/cc-carrosseis-trio /home/claude/cc-trio
# garanta as fontes da marca (Barlow Condensed, Jura, JetBrains Mono) em assets/fonts/
#   — se ausentes, baixe do Google Fonts (github.com/google/fonts) ou caia em DejaVu

# 2. Escreva o spec do lote (schema em references/render-engine.md) e renderize:
python3 /home/claude/cc-trio/assets/render_carrossel.py spec_lote.json /home/claude/out
```

O engine desenha automaticamente, em cada slide: fundo escuro da paleta, grid de linhas finas,
acento lateral 8px + barra inferior 8px, acento `#00a0ff`/cor-da-campanha, badge de plano,
contador NN/05, assinatura CONSTRUÇÃO CONECTADA + @, e o motif visual (dataflow, gantt, esg,
costmatrix, building). Ver `references/render-engine.md` para o schema do spec e os papéis de
slide (`cover`, `body`, `mockup`, `cta`). Ao final, **apresente os 15 PNGs** (present_files),
agrupados por carrossel.

### 5. Sanity check do lote (ver Seção final)

---

## Regras de postura — inegociáveis

```
NUNCA usar:                          SEMPRE usar:
- "Você está perdendo dinheiro"      → "O lucro líquido da sua incorporadora merece auditoria"
- "Sua obra está em risco"           → "Sua obra merece o nível da sua reputação"
- "Antes que seja tarde / 24h / %"   → Reconhecimento de trajetória, visão de longo prazo
- Cor vermelha / triângulo de perigo → Paletas dark navy / grafite / dourado / cyan
- "Melhor que a concorrência"        → Posicionamento pelo worldview do cliente
- "Mate suas planilhas"              → "Não matamos suas planilhas, injetamos verdade nelas"
```

O acento `#00a0ff` (azul CC) deve aparecer em pelo menos 1 elemento visual de cada carrossel.

## Mockup real obrigatório — inegociável

**Cada carrossel do lote DEVE incluir pelo menos um slide com screenshot real da plataforma CC**
(campo `shot` no spec), renderizado dentro da moldura de janela on-brand pelo engine. Isso é
prova de produto e não pode ser substituído por mockup desenhado quando há screenshot disponível.
O engine **aborta** se algum carrossel não tiver `shot`. A skill escolhe qual screenshot encaixa
melhor no eixo do carrossel — ver catálogo em `references/screenshots.md`.

Critério de escolha (eixo → screenshot recomendado):

```
Governança / Financeiro  → quantitativos_ag (QTDS)  ou  materiais_ag (GMAT)  ou  compat_emccamp
Eficiência / Prazo        → planej_ag_gantt (4D)  ou  planej_betel  ou  planej_ag_curvas (curva S)
Captação / ESG            → virtual_hospital (contexto urbano)  ou  planej_ag_curvas
Qualidade / Auditoria     → compat_emccamp (clashes+norma)  ou  docs_jhsf (issues)
```

---

## Especificações técnicas padrão

- **Formato:** carrossel Instagram 1080×1350 (4:5) ou 1080×1080 (1:1) — 5 slides cada
- **CTA destino:** link na bio → diagnóstico/demonstração (varia por carrossel)
- **Volume de áudio:** trilha em ~30% para não competir com a leitura
- **Quantidade por lote:** 3 carrosséis = 15 slides + 3 legendas + 3 conjuntos de hashtags

---

## Sanity check antes de entregar o lote

- [ ] São 3 carrosséis com gatilhos **distintos e complementares**?
- [ ] Cada um tem as 3 camadas completas (Decisor / Designer / Analista)?
- [ ] Cada carrossel tem 5 slides, com Slide 4 = mockup real do produto CC?
- [ ] As 3 legendas estão 100% prontas para colar (sem placeholder)?
- [ ] Cada carrossel termina em #ConstruçãoConectada nas hashtags?
- [ ] Zero terror, zero urgência artificial, zero vermelho/alarme?
- [ ] O acento `#00a0ff` está em pelo menos 1 elemento de cada peça?
- [ ] Persona e plano CC corretos mapeados por carrossel?
- [ ] **Os 15 PNGs foram efetivamente renderizados (3×5) e apresentados ao usuário?**
- [ ] **Cada slide tem o chrome da marca: grid, acento lateral 8px, barra inferior, badge, assinatura?**
- [ ] **Cada carrossel tem pelo menos 1 slide com screenshot REAL da CC (campo `shot`)?**
- [ ] **O screenshot escolhido é coerente com o eixo do carrossel (ver catálogo)?**
- [ ] **Slide 4 de cada carrossel traz o mockup real em moldura de janela (ou motif, se sem screenshot)?**
- [ ] **Nenhum glifo "tofu" (□) — indicadores são desenhados, não caracteres especiais?**

---

## Arquivos de referência

- `references/sop-template.md` — Molde literal das 3 camadas de um carrossel
- `references/temas-carrossel.md` — Banco de ângulos/eixos complementares por persona e plano
- `references/cc-brand.md` — Brand book GVC (paletas, tipografia, proibições visuais)
- `references/render-engine.md` — Schema do spec JSON e papéis de slide para o render-engine
- `references/screenshots.md` — Catálogo de screenshots reais da CC e critério de escolha por eixo
- `references/fundos-estrategicos.md` — Direção de arte de fundos + pipeline de geração de imagem
- `references/ideia-news.md` — Carrossel de opinião do founder + estrutura do pacote de 3 vieses
- `references/checklist-b2b.md` — Régua B2B C-level (16 pontos) para os CARROSSÉIS
- `references/linkedin-thought-leadership.md` — Régua editorial do ARTIGO de LinkedIn
- `assets/render_carrossel.py` — Engine Pillow que gera os PNGs no padrão GVC (papel `founder` incluído)
- `assets/background_director.py` — Diretor de arte: conceitos e prompts de fundo por eixo
- `assets/ideia_news.py` — Orquestrador do Ideia-News (busca temas + Gemini + monta spec)
- `assets/linkedin_article.py` — Gerador de artigo LinkedIn (thought leadership) + resumo de feed
- `assets/fonts/` — Fontes da marca (Barlow Condensed, Jura, JetBrains Mono)
- `assets/screenshots/` — Screenshots reais da plataforma CC (prova de produto, obrigatório)
- `assets/founder/` — Fotos do founder Guilherme Valente (Ideia-News)
- `assets/generated/` — Imagens de fundo geradas pelo gerador conectado (Claude Code)

Leia os arquivos de referência ao montar cada lote. **A entrega sempre inclui os PNGs renderizados.**
