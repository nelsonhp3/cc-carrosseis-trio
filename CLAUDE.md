# cc-carrosseis-trio — Construção Conectada Marketing Skills

Projeto de marketing da **Construção Conectada (CC / GVC Aeco)** — plataforma BIM/ConTech SaaS para construtoras brasileiras.

## Skills disponíveis

| Skill | Ativa com | Descrição |
|---|---|---|
| `cc-collab-carrossel` | "transforme essa reportagem em post" / "collab pitch com [empresa]" | Reportagem real → carrossel 7 slides (1080×1080) com arco narrativo B2B, logo CC, screenshots reais, imagens de fundo da pasta `assets/imagens-fundo/` |
| `cc-carrosseis-trio` (SKILL.md raiz) | "crie 3 carrosséis" / "trio de posts" | Lote de 3 carrosséis com SOP completo |

## Regras fixas desta conta (NUNCA violar)

- **Nunca emoji** em slides ou legendas
- **Nunca vermelho** — paleta: branco + `#0080ff` (azul) + `#c9a227` (dourado)
- **Nunca tom provocativo** — sempre parceiro, nunca vendedor
- **Nunca placeholder de texto** no lugar de imagem real (se faltar imagem, erro explícito)
- **Sempre mostrar todos os textos** ao usuário e aguardar aprovação antes de renderizar

## Assets

```
assets/
  imagens-fundo/     ← 16 imagens geradas (manifest.json com tags semânticas)
  founder/           ← fotos do founder para Ideia-News
```

## Skills em .claude/skills/

```
.claude/skills/cc-collab-carrossel/
  SKILL.md                  ← documentação da skill
  assets/
    render_engine.py        ← motor HTML/CSS + Playwright → PNG 1080x1080
    background_library.py   ← escolhe imagem de fundo por palavras-chave
    copywriting_framework.py ← arco narrativo 7 passos (gancho→CTA)
    exemplo_uso.py          ← template ponta a ponta
    brand/cc_logo.png       ← logo real CC (pixel art)
    fonts/                  ← Barlow Condensed, JetBrains Mono, Jura
  references/
    tom-e-regras.md         ← regras fixas de tom
    arco-narrativo.md       ← framework de copy B2B
    aprovacao.md            ← gate de aprovação obrigatório
    fundos-e-imagens.md     ← como usar a biblioteca de fundos
```

## Renderização

Requer Python 3 + Playwright:
```bash
pip install playwright && playwright install chromium
```
