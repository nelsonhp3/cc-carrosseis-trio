# Fundos Estratégicos — Direção de Arte + Pipeline de Geração de Imagem

Sistema que cria **planos de fundo visuais e estratégicos** para os slides, incluindo
imagens 3D realistas (obra, pessoas, render) em **contraste com o modelo BIM** — o conceito
"tenho um modelo em BIM… e agora?": a ponte do virtual para o físico.

## Arquitetura em 3 camadas

```
1. DIRETOR DE ARTE  (assets/background_director.py)
   Dado o eixo do carrossel, decide o CONCEITO de fundo e produz o PROMPT pronto
   de geração realista, no padrão GVC. É a inteligência estratégica.

2. GERAÇÃO          (Claude Code + gerador de imagem)
   Claude NÃO gera fotos nativamente. Em Claude Code, conecte um gerador via MCP
   (FLUX, Nano Banana, SDXL) ou uma skill de imagem, chame com o prompt da camada 1,
   salve o PNG em assets/generated/. Sem gerador conectado, pule para a camada 3
   usando fundo geométrico rico ou um screenshot BIM como base.

3. COMPOSITOR       (assets/render_carrossel.py -> background())
   Trata qualquer imagem (gerada OU screenshot BIM) com tratamento cinematográfico
   de marca: escurece, aplica duotone/scan/profundidade, vinheta e costura de acento.
```

## Conceitos de fundo por eixo (camada 1)

| Eixo | Conceito | Treatment | Ideia |
|---|---|---|---|
| Governança/Financeiro | Split Virtual↔Real — laje auditável | `split_duotone` | mesmo elemento no BIM (wireframe azul) e na obra real |
| Eficiência/Prazo | Timeline física — canteiro em movimento | `scan_overlay` | obra subindo com malha BIM fantasma sobre os andares futuros |
| Captação/ESG | Render imponente — ativo p/ investidor | `cinematic_depth` | torre pronta, noturna, no contexto urbano |
| Qualidade/Auditoria | Detecção de conflito — raio-X | `scan_overlay` | corte transparente com clash destacado |

Gerar o prompt:
```bash
python3 assets/background_director.py captacao
# -> { concept, why, prompt, negative_prompt, treatment, aspect }
```

## Como o Claude Code executa o pipeline completo

1. Para cada capa (e slides de impacto), chame `background_director.build_prompt(eixo)`.
2. Gere a imagem com o gerador conectado, usando `prompt` + `negative_prompt`, 4:5.
3. Salve em `assets/generated/<carrossel>_<slide>.png`.
4. No spec, aponte `"bg_image": "<arquivo>"` e `"bg_treatment": "<treatment>"`.
   - `bg_image` pode ser um arquivo em `assets/screenshots/` (BIM real) ou caminho absoluto
     para a imagem gerada.
5. Rode o engine — `background()` aplica o tratamento automaticamente.

## Tratamentos de composição (camada 3)

- `split_duotone` — metade esquerda em duotone de marca (virtual), metade direita realista
  (real), com costura vertical em `#00a0ff`. Encena BIM→obra.
- `scan_overlay` — duotone leve + scanlines de acento sobre a foto (estética de varredura).
- `cinematic_depth` — leve blur de profundidade + dessaturação controlada (render imponente).
- (sem treatment) — duotone dark→accent padrão.

Todos escurecem a imagem (brilho ~0.48) e aplicam vinheta para garantir leitura do texto,
e dão um leve crop para baixo (evita a barra de UI no topo de screenshots).

## Sem gerador conectado — fallback rico

Se não houver imagem, `background()` desenha um **fundo geométrico rico**: gradiente vertical,
skyline wireframe com janelas em acento, grid fino e vinheta — bem mais visual que o grid plano.
Nunca volta a um fundo chapado.

## Campos novos no spec (slides de capa/impacto)

```json
{ "role": "cover", "headline": "...", "hl": "...",
  "bg_image": "virtual_hospital.png",   // screenshot BIM ou imagem gerada
  "bg_treatment": "cinematic_depth" }    // split_duotone | scan_overlay | cinematic_depth
```

## Regra de marca para fundos

Mesmo realistas, os fundos seguem o brand book: grade dark navy/teal/âmbar, acento `#00a0ff`
presente, sem vermelho, sem canteiro caótico, sem foto de reunião genérica. O prompt já embute
essas restrições em `STYLE_ANCHORS` e `NEGATIVE`.
