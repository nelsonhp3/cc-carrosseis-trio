#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Carrossel Moura Dubeux x Construção Conectada — v4
Saída: 7 PNGs (Instagram 1080x1080) + REVISAO_SLIDES.txt (texto editável)

Fluxo de revisão:
  1. Revise o REVISAO_SLIDES.txt
  2. Edite os textos que quiser
  3. Rode: python3 regenerar_com_revisao.py REVISAO_SLIDES.txt
  → Gera novos PNGs com os textos atualizados, sem precisar pedir nova geração.
"""
import base64
import sys
from pathlib import Path
from datetime import date

PROJETO     = Path(__file__).parent
SKILL_DIR   = PROJETO / ".claude" / "skills" / "cc-collab-carrossel"
FUNDOS      = PROJETO / "assets" / "imagens-fundo"
SCREENSHOTS = PROJETO / "assets" / "screenshots"
BRAND_LOGO  = SKILL_DIR / "assets" / "brand" / "cc_logo.png"
FONTS_DIR   = SKILL_DIR / "assets" / "fonts"
OUT_ROOT    = PROJETO / "carrosseis_entregues"
SLUG        = f"{date.today()}_moura_dubeux_v4"
OUT         = OUT_ROOT / SLUG
OUT.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(SKILL_DIR / "assets"))
from background_library import BackgroundLibrary
LIB = BackgroundLibrary(FUNDOS)

def b64(path):
    return base64.b64encode(Path(path).read_bytes()).decode()

LOGO_B64 = b64(BRAND_LOGO)

# ─────────────────────────────────────────────────────────────────────────────
# CONTEÚDO DOS 7 SLIDES — edite os textos aqui ou via REVISAO_SLIDES.txt
#
# tipo:
#   "foto_overlay"  → imagem de fundo da pasta imagens-fundo, texto branco em overlay
#   "quote"         → fundo branco limpo, quote em itálico grande
#   "mockup"        → screenshot do produto CC no topo (63%), texto abaixo fundo branco
#   "cta"           → gradiente azul, texto branco, logo CC centralizada
# ─────────────────────────────────────────────────────────────────────────────
SLIDES = [
    {
        "num": 1,
        "tipo": "foto_overlay",
        "kicker": "MOURA DUBEUX × CONSTRUÇÃO CONECTADA",
        "headline": "Por que a decisão do CEO\nda Moura Dubeux de ir\npara o canteiro é a maior\naula de gestão do ano?",
        "body": "Deslize e entenda o que isso revela sobre o futuro da gestão de obras",
        "fonte": "Fonte: Metro Quadrado, 2026",
        "bg_kw": ["capacete", "engenharia", "capa", "pranchas"],
        "overlay": 0.55,
    },
    {
        "num": 2,
        "tipo": "quote",
        "kicker": "O QUE O CEO DA MOURA DUBEUX REVELOU",
        "headline": '"Fazer obras hoje dentro de um\ncusto razoável, que mantenha o\nnível de rentabilidade,\ntem sido desafiador."',
        "body": "Diego Villar, CEO da Moura Dubeux — Metro Quadrado, 2026\n\nQuando a liderança escolhe estar presente na operação,\né porque sabe exatamente onde a margem é protegida.",
        "fonte": "",
        "bg_kw": [],
        "overlay": 0,
    },
    {
        "num": 3,
        "tipo": "foto_overlay",
        "kicker": "O GARGALO DA ESCALA",
        "headline": 'O "olho do dono"\ngarante a margem.\nMas o tempo de\num CEO não escala.',
        "body": "Como replicar esse rigor em dezenas de obras simultâneas\nsem que a diretoria precise estar em todo lugar ao mesmo tempo?",
        "fonte": "",
        "bg_kw": ["cidade", "conectada", "multiplos", "rede"],
        "overlay": 0.62,
    },
    {
        "num": 4,
        "tipo": "foto_overlay",
        "kicker": "A BASE TECNOLÓGICA",
        "headline": "Empresas inovadoras\ncomo a Moura Dubeux\njá usam BIM.\nO que vem a seguir?",
        "body": "O BIM permite projetar com precisão e antecipar problemas no modelo.\nMas a gestão de tempo e execução no canteiro exige uma dimensão a mais.",
        "fonte": "",
        "bg_kw": ["bim", "modelo", "3d", "holografico"],
        "overlay": 0.58,
    },
    {
        "num": 5,
        "tipo": "mockup",
        "kicker": "PLANEJAMENTO 4D EM OPERAÇÃO",
        "headline": "BIM + Cronograma em tempo real.\nUma sala de controle que\nantecipa o canteiro na tela.",
        "legenda": "Tela real da plataforma Construção Conectada — Planejamento 4D",
        "screenshot": str(SCREENSHOTS / "4d_ag.png"),
        "fonte": "",
    },
    {
        "num": 6,
        "tipo": "foto_overlay",
        "kicker": "NÃO É EXCLUSIVIDADE DAS GIGANTES",
        "headline": "Qualquer construtora\npode escalar a visão\nda sua diretoria.",
        "body": "Nós atuamos lado a lado com sua equipe, implementando o 4D\npara que a sua gestão foque na estratégia —\nenquanto garantimos a previsibilidade técnica.",
        "fonte": "",
        "bg_kw": ["cronograma", "gantt", "sala controle", "metricas", "gestao", "reuniao"],
        "overlay": 0.60,
    },
    {
        "num": 7,
        "tipo": "cta",
        "kicker": "CONSTRUÇÃO CONECTADA",
        "headline": "Empresas de alto desempenho\njá sabem: a visão do dono\nnão precisa ter limite\ngeográfico.",
        "body": "Se a sua construtora já domina o BIM e quer avançar\npara o próximo nível de gestão operacional,\nfale com a gente. O link está na bio.",
        "fonte": "construcaoconectada.com",
        "bg_kw": [],
        "overlay": 0,
    },
]


# ─────────────────────────────────────────────────────────────────────────────
# TXT DE REVISÃO — gerado automaticamente, editável para regeneração
# ─────────────────────────────────────────────────────────────────────────────
def gerar_txt_revisao():
    linhas = [
        "REVISÃO DE COPY — CARROSSEL MOURA DUBEUX × CONSTRUÇÃO CONECTADA",
        "=" * 68,
        "Edite os textos abaixo e rode: python3 regenerar_com_revisao.py REVISAO_SLIDES.txt",
        "NÃO altere as linhas que começam com '===', 'TIPO:', 'NUM:'.",
        "Pode editar livremente: KICKER, HEADLINE, BODY, LEGENDA, FONTE.",
        "=" * 68,
        "",
    ]
    for s in SLIDES:
        linhas += [
            f"=== SLIDE {s['num']} ===",
            f"NUM: {s['num']}",
            f"TIPO: {s['tipo']}",
            f"KICKER: {s.get('kicker', '')}",
            f"HEADLINE:\n{s.get('headline', '')}",
            f"BODY:\n{s.get('body', '')}",
        ]
        if s["tipo"] == "mockup":
            linhas.append(f"LEGENDA: {s.get('legenda', '')}")
        linhas += [f"FONTE: {s.get('fonte', '')}", ""]
    return "\n".join(linhas)


# ─────────────────────────────────────────────────────────────────────────────
# CSS E HTML POR TIPO DE SLIDE
# ─────────────────────────────────────────────────────────────────────────────
def _css():
    return f"""
@font-face {{font-family:'Barlow';src:url('file://{FONTS_DIR}/BarlowCondensed-SemiBold.ttf');font-weight:700;}}
@font-face {{font-family:'Barlow';src:url('file://{FONTS_DIR}/BarlowCondensed-Regular.ttf');font-weight:400;}}
*{{margin:0;padding:0;box-sizing:border-box;}}
body{{width:1080px;height:1080px;font-family:'Barlow',sans-serif;overflow:hidden;background:#fff;}}
.slide{{width:1080px;height:1080px;position:relative;display:flex;flex-direction:column;}}
.badge{{display:flex;align-items:center;gap:12px;}}
.badge img{{width:32px;height:32px;}}
.badge-txt{{font-size:18px;font-weight:700;letter-spacing:1px;}}
"""

def _badge(dark=True):
    filt = "filter:brightness(0) invert(1);" if dark else ""
    col = "#fff" if dark else "#1a1a1a"
    return f'<div class="badge"><img src="data:image/png;base64,{LOGO_B64}" style="{filt}"/><span class="badge-txt" style="color:{col};">CONSTRUÇÃO CONECTADA</span></div>'

def _html_foto_overlay(s, bg_path):
    img = b64(bg_path) if bg_path else None
    bg = f'<img src="data:image/png;base64,{img}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:0;"/>' if img else '<div style="position:absolute;inset:0;background:#1a1a2e;z-index:0;"></div>'
    return f"""
<div class="slide" style="position:relative;">
  {bg}
  <div style="position:absolute;inset:0;background:rgba(0,0,0,{s['overlay']});z-index:1;"></div>
  <div style="position:relative;z-index:2;padding:60px;display:flex;flex-direction:column;height:100%;">
    {_badge(dark=True)}
    <div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;">
      <div style="width:56px;height:5px;background:#c9a227;border-radius:3px;margin-bottom:20px;"></div>
      <div style="font-size:21px;font-weight:700;letter-spacing:2px;color:#c9a227;margin-bottom:18px;">{s['kicker']}</div>
      <div style="font-size:62px;font-weight:700;line-height:1.08;color:#fff;white-space:pre-line;">{s['headline']}</div>
      <div style="font-size:24px;color:rgba(255,255,255,0.80);margin-top:22px;line-height:1.55;white-space:pre-line;">{s.get('body','')}</div>
    </div>
    <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:32px;">
      <span style="font-size:15px;color:rgba(255,255,255,0.50);">{s.get('fonte','')}</span>
      <span style="font-size:15px;font-weight:700;color:rgba(255,255,255,0.60);letter-spacing:2px;">0{s['num']} / 07</span>
    </div>
  </div>
</div>"""

def _html_quote(s):
    return f"""
<div class="slide" style="background:#fff;padding:60px;display:flex;flex-direction:column;">
  {_badge(dark=False)}
  <div style="flex:1;display:flex;flex-direction:column;justify-content:center;">
    <div style="width:56px;height:5px;background:#c9a227;border-radius:3px;margin-bottom:22px;"></div>
    <div style="font-size:19px;font-weight:700;letter-spacing:2px;color:#0080ff;margin-bottom:22px;">{s['kicker']}</div>
    <div style="font-size:50px;font-weight:700;line-height:1.18;color:#1a1a1a;font-style:italic;white-space:pre-line;">{s['headline']}</div>
    <div style="font-size:24px;color:#555;line-height:1.6;margin-top:28px;white-space:pre-line;border-left:4px solid #c9a227;padding-left:20px;">{s.get('body','')}</div>
  </div>
  <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:24px;">
    <span style="font-size:15px;color:#aaa;">{s.get('fonte','')}</span>
    <span style="font-size:15px;font-weight:700;color:#0080ff;letter-spacing:2px;">0{s['num']} / 07</span>
  </div>
</div>"""

def _html_mockup(s):
    img = b64(s["screenshot"])
    return f"""
<div class="slide" style="background:#fff;display:flex;flex-direction:column;">
  <div style="width:100%;height:620px;min-height:620px;flex-shrink:0;overflow:hidden;position:relative;background:#0a1628;">
    <img src="data:image/png;base64,{img}" style="width:100%;height:100%;object-fit:cover;object-position:center top;display:block;"/>
    <div style="position:absolute;top:0;left:0;right:0;padding:48px 60px;">
      {_badge(dark=True)}
    </div>
  </div>
  <div style="flex:1;padding:40px 60px;display:flex;flex-direction:column;justify-content:space-between;">
    <div>
      <div style="font-size:19px;font-weight:700;letter-spacing:2px;color:#0080ff;margin-bottom:14px;">{s['kicker']}</div>
      <div style="font-size:40px;font-weight:700;line-height:1.22;color:#1a1a1a;white-space:pre-line;">{s['headline']}</div>
    </div>
    <div style="display:flex;justify-content:space-between;align-items:flex-end;">
      <span style="font-size:14px;color:#999;">{s.get('legenda','')}</span>
      <span style="font-size:15px;font-weight:700;color:#0080ff;letter-spacing:2px;">0{s['num']} / 07</span>
    </div>
  </div>
</div>"""

def _html_cta(s):
    return f"""
<div class="slide" style="background:linear-gradient(150deg,#002d99 0%,#0066ff 60%,#0080ff 100%);padding:68px;display:flex;flex-direction:column;">
  {_badge(dark=True)}
  <div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:28px;">
    <div style="font-size:20px;font-weight:700;letter-spacing:2.5px;color:rgba(255,255,255,0.65);">{s['kicker']}</div>
    <div style="font-size:58px;font-weight:700;line-height:1.12;color:#fff;white-space:pre-line;">{s['headline']}</div>
    <div style="font-size:26px;color:rgba(255,255,255,0.85);line-height:1.55;white-space:pre-line;">{s.get('body','')}</div>
  </div>
  <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:24px;">
    <span style="font-size:16px;color:rgba(255,255,255,0.55);">{s.get('fonte','')}</span>
    <span style="font-size:15px;font-weight:700;color:rgba(255,255,255,0.70);letter-spacing:2px;">07 / 07</span>
  </div>
</div>"""

def build_html(s, bg_path=None):
    tipo = s["tipo"]
    if tipo == "foto_overlay":
        body = _html_foto_overlay(s, bg_path)
    elif tipo == "quote":
        body = _html_quote(s)
    elif tipo == "mockup":
        body = _html_mockup(s)
    else:
        body = _html_cta(s)
    return f"<html><head><meta charset='utf-8'><style>{_css()}</style></head><body>{body}</body></html>"


# ─────────────────────────────────────────────────────────────────────────────
# RENDER PNGs
# ─────────────────────────────────────────────────────────────────────────────
def render_pngs(slides=None, out_dir=None):
    from playwright.sync_api import sync_playwright
    slides  = slides  or SLIDES
    out_dir = Path(out_dir) if out_dir else OUT
    out_dir.mkdir(parents=True, exist_ok=True)

    usados, paths = [], []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page    = browser.new_page(viewport={"width": 1080, "height": 1080})
        for s in slides:
            bg = LIB.escolher(s.get("bg_kw",[]), excluir=usados) if s.get("bg_kw") else None
            if bg: usados.append(bg)
            html = build_html(s, bg)
            hf   = out_dir / f"slide_{s['num']:02d}.html"
            hf.write_text(html, encoding="utf-8")
            page.goto(f"file://{hf}")
            page.wait_for_load_state("networkidle")
            page.wait_for_timeout(300)
            pf = out_dir / f"slide_{s['num']:02d}.png"
            page.screenshot(path=str(pf))
            paths.append(pf)
            print(f"  Slide {s['num']} ({s['tipo']}) -> {pf.name}")
        browser.close()
    return paths


# ─────────────────────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    import shutil
    print(f"\nGerando carrossel em: {OUT}\n")
    print("► PNGs (Instagram 1080×1080)...")
    pngs = render_pngs()

    txt_path = OUT / "REVISAO_SLIDES.txt"
    txt_path.write_text(gerar_txt_revisao(), encoding="utf-8")
    print(f"  TXT de revisão -> {txt_path.name}")

    legenda = """Moura Dubeux × Construção Conectada: quando liderança e tecnologia se encontram.

A reportagem do Metro Quadrado mostrou Diego Villar, CEO da Moura Dubeux, priorizando presença no canteiro — uma liderança que sabe exatamente onde a margem de um projeto é protegida.

Essa postura revela algo que poucas construtoras dominam: a gestão de obras de alta performance começa na linha de frente. E escalar essa visão é o próximo passo que separa as empresas líderes das demais.

Para construtoras que já dominam o BIM, a evolução natural é o Planejamento 4D: integra o modelo ao cronograma em tempo real e cria uma sala de controle que antecipa problemas no canteiro — antes de chegarem ao campo.

Múltiplos canteiros, uma única visão. O olho do dono em escala.

Quer entender como isso funciona na prática? O link está na bio.

#ConstruçãoCivil #BIM #Planejamento4D #MouraDubeux #ConstruçãoConectada #GestãoDeObras #Inovação #ConTech"""

    (OUT / "LEGENDA_INSTAGRAM.txt").write_text(legenda, encoding="utf-8")

    desktop = Path.home() / "Desktop" / "CC-Carrosseis" / SLUG
    if desktop.parent.exists():
        shutil.copytree(OUT, desktop, dirs_exist_ok=True)

    print(f"\n{'='*60}")
    print(f"Entregues em: {OUT}")
    print(f"  {len(pngs)} PNGs prontos para Instagram")
    print(f"  REVISAO_SLIDES.txt — edite e rode regenerar_com_revisao.py")
    print(f"  LEGENDA_INSTAGRAM.txt")
    print(f"{'='*60}\n")
