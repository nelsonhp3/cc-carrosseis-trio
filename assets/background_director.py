# Diretor de Arte de Fundos — Estratégia + Prompts de Geração
# =============================================================
# A "habilidade estratégica" de criação de planos de fundo.
# Dado o eixo do carrossel, decide o CONCEITO de fundo e produz o PROMPT
# pronto para um gerador de imagem (FLUX / Nano Banana / SDXL via MCP no
# Claude Code, ou API de imagem). Tudo dentro do brand book GVC.
#
# Filosofia visual: "Arquitetura do Silêncio" + a ponte BIM -> Real
# ("tenho um modelo em BIM... e agora?"). O fundo nunca é decoração:
# ele encena a transição do virtual (modelo) para o físico (obra/pessoas).

# Âncoras de estilo herdadas do brand book (sempre presentes no prompt)
STYLE_ANCHORS = (
    "cinematic architectural photography, dark navy and deep blue color grade, "
    "single electric-blue accent light (#00a0ff), high contrast, volumetric haze, "
    "shallow depth of field, premium corporate mood, no text, no logos, no watermark, "
    "clean negative space on one side for typography, 4:5 vertical composition"
)

NEGATIVE = (
    "no red, no alarm colors, no chaotic messy site, no generic stock business meeting, "
    "no cartoon, no lens flare clutter, no warped hands, no readable text"
)

# Conceitos de fundo por eixo de carrossel.
# Cada conceito tem: nome, descrição estratégica (por que esse fundo serve ao eixo),
# o prompt de geração realista, e o "treatment" de composição que o engine aplica
# caso a imagem seja gerada (ou caso se use um screenshot BIM como base).
CONCEPTS = {
    "governanca": {
        "name": "Split Virtual↔Real — laje auditável",
        "why": "Governança vive da rastreabilidade: o fundo mostra o mesmo elemento "
               "estrutural existindo no modelo BIM (wireframe azul) e na obra real (concreto "
               "aparente), provando que cada número tem lastro físico.",
        "prompt": "A split-frame image: left half a precise BIM wireframe of a reinforced "
                  "concrete floor slab and columns glowing in electric blue lines on dark "
                  "background; right half the SAME structure built in real life, raw concrete, "
                  "an engineer in safety gear reviewing a tablet, soft daylight. Seamless morph "
                  "between virtual model and real construction. " + STYLE_ANCHORS,
        "treatment": "split_duotone",
    },
    "prazo": {
        "name": "Timeline física — canteiro em movimento",
        "why": "Prazo é antecipação: o fundo sugere movimento e sequência (4D), com a obra "
               "real avançando sob uma malha de planejamento sobreposta.",
        "prompt": "Wide cinematic shot of an active high-rise construction site at blue hour, "
                  "tower crane, workers in motion blur, structure rising floor by floor, "
                  "a faint translucent BIM wireframe overlay aligned to the real building "
                  "showing future floors as glowing blue ghost geometry. Sense of forward "
                  "momentum and sequence. " + STYLE_ANCHORS,
        "treatment": "scan_overlay",
    },
    "captacao": {
        "name": "Render imponente — ativo para o investidor",
        "why": "Captação vende status e visão: o fundo é um render arquitetônico noturno, "
               "imponente, do empreendimento pronto no contexto urbano — o objeto de desejo "
               "do fundo de investimento.",
        "prompt": "Majestic night architectural render of a completed premium residential "
                  "tower in an upscale urban context, glass facade reflecting city lights, "
                  "warm interior glow, subtle electric-blue rim light, financial-district "
                  "skyline behind, sense of value and prestige, drone perspective. "
                  + STYLE_ANCHORS,
        "treatment": "cinematic_depth",
    },
    "qualidade": {
        "name": "Detecção de conflito — raio-X do modelo",
        "why": "Qualidade/auditoria: o fundo mostra um corte transparente do modelo onde "
               "duas disciplinas se cruzam, como um raio-X técnico que revela o invisível.",
        "prompt": "Close-up of a transparent BIM model cross-section, MEP pipes and "
                  "structural beams intersecting, one clash highlighted with a soft glowing "
                  "blue marker, x-ray aesthetic, dark technical background, depth haze. "
                  + STYLE_ANCHORS,
        "treatment": "scan_overlay",
    },
}

# Mapa eixo declarado no spec -> conceito
AXIS_TO_CONCEPT = {
    "governanca": "governanca", "financeiro": "governanca", "auditoria": "qualidade",
    "prazo": "prazo", "eficiencia": "prazo",
    "captacao": "captacao", "esg": "captacao",
    "qualidade": "qualidade",
}

def concept_for_axis(axis_key):
    """Retorna o conceito de fundo para um eixo (string livre, case-insensitive)."""
    a = (axis_key or "").lower()
    for k, c in AXIS_TO_CONCEPT.items():
        if k in a:
            return CONCEPTS[c]
    return CONCEPTS["governanca"]

def build_prompt(axis_key, extra=""):
    """Monta o prompt de geração pronto para colar/chamar no gerador de imagem."""
    c = concept_for_axis(axis_key)
    p = c["prompt"]
    if extra:
        p += " " + extra
    return {
        "concept": c["name"],
        "why": c["why"],
        "prompt": p,
        "negative_prompt": NEGATIVE,
        "treatment": c["treatment"],
        "aspect": "4:5",
    }

if __name__ == "__main__":
    import json, sys
    axis = sys.argv[1] if len(sys.argv) > 1 else "governanca"
    print(json.dumps(build_prompt(axis), ensure_ascii=False, indent=2))
