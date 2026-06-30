---
name: cc-collab-carrossel
description: >
  Transforma uma reportagem real sobre um CEO/empresa do setor de construção em um
  carrossel de 7 slides (Instagram/LinkedIn, 1080x1080) que usa a empresa citada como
  gancho de autoridade e propõe uma collab/parceria — nunca uma venda, nunca apontando
  falha. Use esta skill quando o usuário pedir para "transformar uma reportagem em
  post", "fazer um carrossel sobre [CEO/empresa] citando a matéria", "criar uma collab
  pitch com [empresa]", ou similar, e quando fornecer uma URL de notícia do setor.
  Produz: rascunho de copy completo (mostrado para aprovação explícita antes de
  renderizar), e os 7 PNGs finais com logo real, screenshots reais de produto e ícones
  — nunca placeholders de texto no lugar de imagem.
---

# CC Collab Carrossel — Reportagem real → carrossel de parceria

## O que esta skill faz

A partir de uma reportagem real (URL) sobre um CEO ou empresa do setor de construção,
gera um carrossel de 7 slides que:

1. Usa a notícia como **gancho de autoridade** (não como crítica).
2. Reconhece o **mérito** do que a empresa já faz (nunca aponta falha/deficiência).
3. Mostra a evolução tecnológica natural (ex: BIM → Planejamento 4D) com **screenshot
   real** do produto Construção Conectada.
4. **Expande o funil**: a partir do slide 6, deixa claro que qualquer empresa do
   setor pode acessar essa evolução via parceria — não é exclusividade da gigante citada.
5. Fecha com **CTA duplo**: convite à empresa citada (collab/case) + convite ao
   mercado em geral (lead).

Este é o pipeline completo que produziu o carrossel "Moura Dubeux × CC" — generalizado
para qualquer reportagem nova, com três módulos reutilizáveis:

| Módulo | Arquivo | Função |
|---|---|---|
| Copywriting | `assets/copywriting_framework.py` | Gera o rascunho de texto dos 7 slides + legenda, seguindo o arco narrativo (ver `references/arco-narrativo.md`) |
| Biblioteca de fundos | `assets/background_library.py` | Lê uma pasta de imagens reais (screenshots/fotos) e escolhe a certa por contexto, sem placeholder |
| Render engine | `assets/render_engine.py` | Monta e renderiza os 7 PNGs (1080x1080) via Playwright, com logo real, ícones SVG e paleta fixa |

`assets/exemplo_uso.py` mostra o fluxo ponta a ponta — use-o como template.

## Fluxo de produção (sempre nesta ordem)

### 1. Extrair dados da reportagem
Use WebFetch na URL fornecida pelo usuário para extrair: nome do CEO/executivo,
cargo, empresa, citação direta (texto exato entre aspas), nome do veículo, ano, e
o contexto/desafio de mercado mencionado. Preencha um `DadosReportagem`
(`assets/copywriting_framework.py`).

### 2. Gerar e mostrar o rascunho de copy — NUNCA pular
Chame `gerar_rascunho()` (ver `assets/exemplo_uso.py`). Isso imprime todos os 7
slides + legenda + o checklist de qualidade. **Cole esse rascunho completo na
conversa com o usuário e peça aprovação explícita antes de renderizar.** Isto é
regra fixa desta conta — ver `references/aprovacao.md`. Nunca renderize PNGs
antes do "sim" do usuário.

Ao montar o rascunho, releia `references/tom-e-regras.md` e
`references/arco-narrativo.md` — não copie automaticamente um exemplo de copy que
o usuário cole na conversa se ele contradizer as regras de tom (ex: exemplos com
emoji); use o exemplo só para a profundidade da estrutura argumentativa.

### 3. Preparar as imagens reais
Pergunte ao usuário (ou verifique) se há uma pasta com screenshots/fotos reais do
produto/obra. Aponte `backgrounds_dir` para essa pasta (pode ser uma pasta do
Google Drive sincronizada localmente, ou `assets/backgrounds/` desta skill). Se
o usuário ainda não tiver os arquivos, gere um `manifest.json` modelo com
`BackgroundLibrary.escrever_manifest_modelo()` e peça para ele confirmar/editar
as tags antes de renderizar. **Nunca substitua imagem ausente por texto entre
colchetes** — se faltar imagem, pare e peça o arquivo.

### 4. Renderizar e entregar
Só após aprovação: chame `renderizar()` (ver `assets/exemplo_uso.py`), copie os
PNGs para uma pasta de entrega datada, e mostre os 7 slides renderizados na
conversa para confirmação visual final.

## Replicar em outro projeto / "Claude Design"

Esta skill é autocontida (fontes, logo, ícones, engine e framework de copy estão
em `assets/`). Para reaproveitar em outro produto/marca:

1. Copie a pasta `cc-collab-carrossel/` inteira.
2. Troque `assets/brand/cc_logo.png` pela logo real do novo produto.
3. Ajuste `brand_label` no `CarrosselBuilder` (texto ao lado da logo).
4. Ajuste a paleta em `render_engine.py` (`_css_base()`, variáveis `--blue`/`--gold`)
   se a marca nova não usar azul/dourado — mas mantenha a regra "nunca vermelho"
   só se for regra dessa conta específica; para outra marca, redefina as regras de
   tom em `references/tom-e-regras.md`.
5. Aponte `backgrounds_dir` para a pasta de assets reais do novo produto.

## Regras fixas (não negociáveis nesta conta)

Ver `references/tom-e-regras.md`: nunca emoji, nunca vermelho, nunca tom
provocativo, sempre parceiro. Teste de aprovação de copy: *"se eu fosse a empresa
citada, eu aceitaria uma collab com o que está escrito?"*
