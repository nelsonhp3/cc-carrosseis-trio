# Ideia-News — Carrossel de Opinião do Founder

Carrossel em que a CC busca os **3 assuntos mais comentados** do momento (construção,
industrialização, tecnologia, economia do setor) e o founder **Guilherme Valente** dá sua
leitura sobre cada um, sempre puxando para inovação / industrialização / tecnologia na
construção. Usa as **fotos reais do founder** como âncora visual.

## Lugar no pacote (3 vieses por lote)

A partir de agora, cada **pacote** entrega 3 carrosséis com vieses definidos:

```
1. IDEIA-NEWS        → opinião do founder sobre os 3 assuntos em alta (este arquivo)
2. PILAR DE VALOR    → governança | prazo | captação/ESG (com mockup real obrigatório)
3. LIVRE (à escolha) → a skill escolhe um 3º ângulo complementar do banco de temas
```

O carrossel 1 (Ideia-News) e o 3 (livre) são definidos pela skill; o 2 cobre um pilar de produto.

## Pipeline (roda no Claude Code — rede livre)

```
1. BUSCAR ASSUNTOS
   - O agente Claude Code faz a busca web dos 3 temas mais comentados, OU
   - ideia_news.py --suggest pede ao Gemini para sugerir.

2. OPINIÃO DO FOUNDER (Gemini)
   ideia_news.py chama a API Gemini com a persona de Guilherme Valente e,
   para cada assunto, gera { headline, hl, body } no tom de parceria da CC.

3. MONTAR SPEC
   Gera spec de 5 slides: founder(capa) -> 3 ideias(body) -> founder(CTA).

4. RENDER
   python3 render_carrossel.py spec_ideianews.json <saida>
```

Comando:
```bash
export GEMINI_API_KEY="sua-chave"          # NUNCA hardcode; rotacione se exposta
python3 assets/ideia_news.py --topics "construção industrializada" "IA na engenharia" "crédito verde" --out spec_ideianews.json
# ou: python3 assets/ideia_news.py --suggest --out spec_ideianews.json
python3 assets/render_carrossel.py spec_ideianews.json /saida
```

## Slide `founder` (novo papel no engine)

```json
{ "role": "founder",
  "photo": "guilherme_blazer_bracos.jpg",   // assets/founder/
  "side": "right",                            // right | left
  "kicker": "Ideia-News · O que o mercado comenta",
  "headline": "...", "hl": "...", "body": "...",
  "name": "Guilherme Valente",
  "title": "Founder · Construção Conectada" }  // NOTE: 'title', não 'role' (colide)
```

O engine compõe a foto num dos lados com fade suave + duotone leve (integra o blazer azul ao
navy da marca) e costura de acento `#00a0ff`; o texto vai no lado oposto.

### Fotos do founder disponíveis (`assets/founder/`)
- `guilherme_blazer_bracos.jpg` — blazer, braços cruzados (autoridade) → capas
- `guilherme_blazer_aberto.jpg` — blazer aberto (acessível) → CTA
- `guilherme_blazer_palmeira.jpg` — blazer, enquadramento mais solto
- `guilherme_camisa.jpg` — camisa casual (próximo) → posts mais informais

## Regra de validação

Carrosséis Ideia-News (que contêm slides `founder`) são **dispensados** da regra de mockup
real obrigatório — são peças de opinião, não de produto. Os outros carrosséis do pacote seguem
exigindo `shot`.

## Integrações opcionais (Claude Code)

- **Ícones vetoriais:** Iconify / Lucide para enriquecer slides (SVG on-brand).
- **Imagem de fundo:** Gemini image (nano-banana) para fundos realistas — ver
  `references/fundos-estrategicos.md`. Mesma chave `GEMINI_API_KEY`.

## Tom (inviolável)

Opinião com autoridade tranquila e parceria — nunca terror, urgência artificial ou
"você está perdendo dinheiro". Reconhece a trajetória do setor e oferece leitura de futuro.
