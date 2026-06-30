# Render Engine — Schema do Spec e Papéis de Slide

O engine `assets/render_carrossel.py` recebe um **spec JSON** descrevendo o lote e gera
os 15 PNGs (1080×1350) no padrão visual GVC. Uso:

```bash
python3 assets/render_carrossel.py spec_lote.json /caminho/saida
```

---

## Estrutura do spec

```json
{
  "carrosseis": [
    {
      "palette": "navy",            // navy | teal | amber | purple
      "plan": "Domus / Nexus",      // texto do badge inferior direito
      "layer": "Governança · Financeiro",  // tag superior esquerda
      "slides": [ /* exatamente 5 slides */ ]
    }
  ]
}
```

### Paletas (alinhadas ao cc-brand.md)

| chave | uso | fundo | acento |
|---|---|---|---|
| `navy`   | Governança/Financeiro (Godin)     | `#001e78` | `#00a0ff` |
| `teal`   | Eficiência/Prazo (Sutherland)     | `#04342C` | `#1D9E75` |
| `amber`  | Captação/ESG (Williams)           | `#412402` | `#EF9F27` |
| `purple` | Sistema/Técnico (Schwartz)        | `#26215C` | `#7F77DD` |

> Mesmo em teal/amber/purple, o engine mantém o DNA da marca: o grid e elementos de dados
> usam o acento da campanha; reserve `#00a0ff` para pelo menos 1 elemento quando a paleta
> não for navy (ex.: detalhe do motif).

---

## Papéis de slide (`role`)

| role | função | campos usados |
|---|---|---|
| `cover`  | Capa com falácia-âncora        | `kicker`, `headline`, `hl`, `motif` |
| `body`   | Desenvolvimento/contraste      | `kicker`, `headline`, `hl`, `body`, `motif`, `big` |
| `mockup` | **Prova de produto (Slide 4)** | `kicker`, `headline`, `body`, `motif` |
| `cta`    | Fechamento + botão desenhado   | `headline`, `hl`, `button` |

### Campos por slide

- `headline` — frase principal (Barlow Condensed; quebra automática).
- `hl` — trecho exato da headline a colorir com o acento (ex.: `"lucro líquido"`).
- `kicker` — tag/categoria em mono uppercase acima da headline.
- `body` — corpo em Jura (cor secundária).
- `motif` — conceito visual: `dataflow` (Excel↔3D), `gantt` (4D), `esg` (dashboard),
  `costmatrix` (3D→tabela de custo), `building` (skyline wireframe).
- `shot` — **nome do screenshot real** em `assets/screenshots/` (ver `references/screenshots.md`).
  Quando presente no slide `mockup`, o engine compõe a imagem real numa moldura de janela
  on-brand em vez do motif desenhado. **Cada carrossel precisa de ≥1 slide com `shot`** — o
  engine aborta se faltar.
- `frame_title` — título exibido na barra da moldura de janela (ex.: `"CC · QTDS · QUANTITATIVOS"`).
- `button` — texto do botão (apenas em `cta`).
- `big` — `true` para headline de corpo em tamanho maior (slides de afirmação forte).

O engine injeta automaticamente: contador `NN / 05`, badge de plano, assinatura
`CONSTRUÇÃO CONECTADA / @construcaoconectada`, acento lateral 8px e barra inferior 8px.

---

## Regra do Slide 4 + screenshot obrigatório

Todo carrossel tem `role: "mockup"` no slide 4. **Pelo menos um slide do carrossel deve trazer
um screenshot real** via `shot` (normalmente o próprio slide 4). Sem `shot` em nenhum slide, o
engine aborta. Quando não há screenshot adequado, use um `motif` de produto
(`costmatrix`, `gantt`, `esg`) — mas a prova real (`shot`) é sempre preferida.

## Fontes

`assets/fonts/` deve conter Barlow Condensed (SemiBold/Regular/Light), Jura e JetBrains Mono.
Se ausentes, baixe de `github.com/google/fonts`. Sem elas, troque para DejaVu no topo do engine.

## Proibições (herdadas do brand book)

Sem vermelho, sem triângulo de alarme, sem fundo branco, sem gradiente pesado,
sem glifos especiais que possam virar "tofu" — todo indicador é desenhado (retângulos/barras).
