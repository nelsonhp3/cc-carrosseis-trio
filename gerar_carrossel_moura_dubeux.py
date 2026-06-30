#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Carrossel Moura Dubeux x Construção Conectada — v3 Definitivo
Gera DOIS formatos em paralelo, do mesmo conteúdo:
  1. 7 PNGs 1080x1080  → prontos para Instagram
  2. 1 arquivo .pptx   → editável em Google Slides, Keynote ou PowerPoint

Para re-exportar após editar o .pptx no Google Slides:
  Arquivo → Fazer download → PNG (para a apresentação)
Não precisa pedir nova geração.
"""
import base64
import sys
from pathlib import Path
from datetime import date

# ── paths ──────────────────────────────────────────────────────────────────
PROJETO = Path(__file__).parent
SKILL_DIR = PROJETO / ".claude" / "skills" / "cc-collab-carrossel"
FUNDOS = PROJETO / "assets" / "imagens-fundo"
BRAND_LOGO = SKILL_DIR / "assets" / "brand" / "cc_logo.png"
FONTS_DIR = SKILL_DIR / "assets" / "fonts"
OUT_ROOT = PROJETO / "carrosseis_entregues"
SLUG = f"{date.today()}_moura_dubeux_v3"
OUT = OUT_ROOT / SLUG
OUT.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(SKILL_DIR / "assets"))
from background_library import BackgroundLibrary

LIB = BackgroundLibrary(FUNDOS)


def b64(path):
    return base64.b64encode(Path(path).read_bytes()).decode()


LOGO_B64 = b64(BRAND_LOGO)

# ── conteúdo dos 7 slides ──────────────────────────────────────────────────
# bg_kw: palavras-chave para escolher imagem de fundo da biblioteca
# overlay: opacidade da camada escura sobre a imagem (0.0–1.0)
# dark_mode: True = texto branco sobre fundo escuro; False = texto escuro (fundo claro)

SLIDES = [
    {
        "num": 1,
        "tipo": "gancho",
        "kicker": "MOURA DUBEUX × PLANEJAMENTO 4D",
        "headline": "Por que a decisão do CEO\nda Moura Dubeux de ir\npara o canteiro é a maior\naula de gestão do ano?",
        "body": "Deslize e entenda o impacto no mercado",
        "fonte": "Fonte: Metro Quadrado, 2026",
        "bg_kw": ["capacete", "engenharia", "capa", "pranchas", "escritorio"],
        "overlay": 0.55,
        "dark_mode": True,
    },
    {
        "num": 2,
        "tipo": "quote",
        "kicker": "A DOR DO MERCADO",
        "headline": "\u201cFazer obras hoje dentro\nde um custo razoável,\nque mantenha o nível de\nrentabilidade, tem sido\ndesafiador.\u201d",
        "body": "Diego Villar, CEO da Moura Dubeux\nPara estancar o vazamento de caixa,\na alta gestão precisou colocar o pé na lama.",
        "fonte": "Fonte: Metro Quadrado, 2026",
        "bg_kw": [],
        "overlay": 0,
        "dark_mode": False,
    },
    {
        "num": 3,
        "tipo": "gargalo",
        "kicker": "O GARGALO DA ESCALA",
        "headline": "O \u201colho do dono\u201d garante\na margem. Mas o tempo\nde um CEO não escala.",
        "body": "Como replicar o rigor executivo em dezenas\nde obras simultâneas sem que a diretoria\nprecise morar no canteiro?",
        "fonte": "",
        "bg_kw": ["cidade", "conectada", "multiplos", "escala", "rede"],
        "overlay": 0.60,
        "dark_mode": True,
    },
    {
        "num": 4,
        "tipo": "reconhecimento",
        "kicker": "A BASE TECNOLÓGICA",
        "headline": "Empresas como a Moura\nDubeux já usam BIM\npara projetar e otimizar.",
        "body": "Mas apenas ter o projeto em 3D não escala\na gestão de tempo e execução\nno dia a dia da obra.",
        "fonte": "",
        "bg_kw": ["bim", "modelo", "3d", "holografico", "edificio"],
        "overlay": 0.55,
        "dark_mode": True,
    },
    {
        "num": 5,
        "tipo": "solucao",
        "kicker": "O PRÓXIMO PASSO NATURAL",
        "headline": "BIM + Cronograma =\nPlanejamento 4D.",
        "body": "Uma \"sala de controle digital\" que antecipa\nerros e atrasos na tela muito antes\nde acontecerem no canteiro.",
        "fonte": "",
        "bg_kw": ["4d", "cronograma", "gantt", "planejamento", "canteiro"],
        "overlay": 0.58,
        "dark_mode": True,
    },
    {
        "num": 6,
        "tipo": "parceria",
        "kicker": "CONSTRUÇÃO CONECTADA",
        "headline": "Isso não é exclusividade\ndas gigantes.\nQualquer construtora\npode escalar.",
        "body": "Atuamos lado a lado com sua equipe implementando\no 4D para que a gestão foque na estratégia\nenquanto garantimos a previsibilidade técnica.",
        "fonte": "",
        "bg_kw": ["pilar", "equipe", "engenheiros", "parceria", "wireframe"],
        "overlay": 0.60,
        "dark_mode": True,
    },
    {
        "num": 7,
        "tipo": "cta",
        "kicker": "VAMOS CONVERSAR",
        "headline": "Quer escalar a visão\nda sua diretoria\nsem triplicar a equipe?",
        "body": "@mouradubeux_oficial — adoraríamos documentar\nesse case com vocês.\n\nDiretor ou gestor: mande um direct\ne vamos conversar sobre a sua construtora.",
        "fonte": "construcaoconectada.com",
        "bg_kw": [],
        "overlay": 0,
        "dark_mode": False,
    },
]


# ── PNG via Playwright ─────────────────────────────────────────────────────

ICONS = {
    "arrow": '<svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14"/><path d="M13 6l6 6-6 6"/></svg>',
    "save":  '<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11l5 5v11a2 2 0 0 1-2 2z"/><polyline points="17,21 17,13 7,13 7,21"/><polyline points="7,3 7,8 15,8"/></svg>',
}


def _css():
    return f"""
@font-face {{font-family:'Barlow';src:url('file://{FONTS_DIR}/BarlowCondensed-SemiBold.ttf');font-weight:700;}}
@font-face {{font-family:'Barlow';src:url('file://{FONTS_DIR}/BarlowCondensed-Regular.ttf');font-weight:400;}}
*{{margin:0;padding:0;box-sizing:border-box;}}
:root{{--blue:#0080ff;--gold:#c9a227;--ink:#1a1a1a;--gray:#666;}}
body{{width:1080px;height:1080px;font-family:'Barlow',sans-serif;overflow:hidden;}}
.slide{{width:1080px;height:1080px;position:relative;display:flex;flex-direction:column;}}
.bg{{position:absolute;inset:0;z-index:0;}}
.bg img{{width:100%;height:100%;object-fit:cover;display:block;}}
.overlay{{position:absolute;inset:0;z-index:1;}}
.content{{position:relative;z-index:2;flex:1;display:flex;flex-direction:column;padding:64px;}}
.badge{{display:flex;align-items:center;gap:12px;margin-bottom:auto;}}
.badge img{{width:32px;height:32px;}}
.badge-txt{{font-size:18px;font-weight:700;letter-spacing:1px;}}
.kicker{{font-size:20px;font-weight:700;letter-spacing:2px;margin-bottom:20px;}}
.headline{{font-size:64px;font-weight:700;line-height:1.10;white-space:pre-line;}}
.body-txt{{font-size:26px;font-weight:400;line-height:1.5;white-space:pre-line;margin-top:24px;}}
.footer{{display:flex;justify-content:space-between;align-items:flex-end;margin-top:auto;padding-top:32px;}}
.fonte{{font-size:16px;}}
.pagenum{{font-size:16px;font-weight:700;letter-spacing:2px;}}
.quote-mark{{font-size:160px;font-weight:700;line-height:0.8;opacity:0.15;}}
.accent-bar{{width:60px;height:6px;border-radius:3px;margin-bottom:24px;}}
.btn{{display:inline-flex;align-items:center;gap:12px;padding:20px 32px;border-radius:12px;font-size:22px;font-weight:700;margin-top:24px;width:fit-content;}}
"""


def _build_html(s, bg_path):
    dark = s["dark_mode"]
    text_col = "#ffffff" if dark else "#1a1a1a"
    sub_col = "rgba(255,255,255,0.80)" if dark else "#555555"
    kicker_col = "#c9a227" if dark else "#0080ff"
    fonte_col = "rgba(255,255,255,0.60)" if dark else "#999999"
    badge_filter = "filter:brightness(0) invert(1);" if dark else ""

    bg_html = ""
    if bg_path:
        img_b64 = b64(bg_path)
        bg_html = f"""
        <div class="bg"><img src="data:image/png;base64,{img_b64}"/></div>
        <div class="overlay" style="background:rgba(0,0,0,{s['overlay']});"></div>"""
    else:
        bg_color = "#ffffff" if not dark else "#0d1117"
        bg_html = f'<div class="bg" style="background:{bg_color};"></div>'

    # ---- Variantes de layout por tipo ----
    tipo = s["tipo"]

    if tipo == "quote":
        inner = f"""
        <div class="badge" style="margin-bottom:0;">
          <img src="data:image/png;base64,{LOGO_B64}" style="{badge_filter}"/>
          <span class="badge-txt" style="color:{text_col};">CONSTRUÇÃO CONECTADA</span>
        </div>
        <div style="flex:1;display:flex;flex-direction:column;justify-content:center;">
          <div class="accent-bar" style="background:var(--gold);"></div>
          <div class="kicker" style="color:{kicker_col};">{s['kicker']}</div>
          <div style="font-size:56px;font-weight:700;line-height:1.2;color:{text_col};white-space:pre-line;font-style:italic;">
            {s['headline']}
          </div>
          <div class="body-txt" style="color:{sub_col};">{s['body']}</div>
        </div>"""

    elif tipo == "cta":
        inner = f"""
        <div style="flex:1;display:flex;flex-direction:column;background:linear-gradient(135deg,#003399 0%,#0080ff 100%);">
          <div style="padding:64px;display:flex;flex-direction:column;height:100%;">
            <div class="badge" style="margin-bottom:0;">
              <img src="data:image/png;base64,{LOGO_B64}" style="filter:brightness(0) invert(1);width:40px;height:40px;"/>
              <span class="badge-txt" style="color:#fff;font-size:20px;">CONSTRUÇÃO CONECTADA</span>
            </div>
            <div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:24px;">
              <div class="kicker" style="color:rgba(255,255,255,0.70);letter-spacing:2px;">{s['kicker']}</div>
              <div style="font-size:62px;font-weight:700;line-height:1.12;color:#fff;white-space:pre-line;">{s['headline']}</div>
              <div style="font-size:24px;color:rgba(255,255,255,0.85);line-height:1.55;white-space:pre-line;">{s['body']}</div>
            </div>
            <div class="footer">
              <span style="color:rgba(255,255,255,0.60);font-size:16px;">{s['fonte']}</span>
              <span style="color:#fff;font-size:16px;font-weight:700;">07 / 07</span>
            </div>
          </div>
        </div>"""
        return f"<html><head><meta charset='utf-8'><style>{_css()}</style></head><body><div class='slide'>{inner}</div></body></html>"

    else:
        inner = f"""
        <div class="badge">
          <img src="data:image/png;base64,{LOGO_B64}" style="{badge_filter}"/>
          <span class="badge-txt" style="color:{text_col};">CONSTRUÇÃO CONECTADA</span>
        </div>
        <div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;padding-bottom:8px;">
          <div class="accent-bar" style="background:var(--gold);"></div>
          <div class="kicker" style="color:{kicker_col};">{s['kicker']}</div>
          <div class="headline" style="color:{text_col};">{s['headline']}</div>
          <div class="body-txt" style="color:{sub_col};">{s['body']}</div>
        </div>"""

    footer = f"""
    <div class="footer">
      <span class="fonte" style="color:{fonte_col};">{s['fonte']}</span>
      <span class="pagenum" style="color:{fonte_col};">0{s['num']} / 07</span>
    </div>"""

    return f"""<html><head><meta charset='utf-8'><style>{_css()}</style></head><body>
<div class='slide'>
  {bg_html}
  <div class='content'>
    {inner}
    {footer}
  </div>
</div></body></html>"""


def render_pngs():
    from playwright.sync_api import sync_playwright
    usados = []
    paths = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1080, "height": 1080})
        for s in SLIDES:
            bg_path = LIB.escolher(s["bg_kw"], excluir=usados) if s["bg_kw"] else None
            if bg_path:
                usados.append(bg_path)
            html = _build_html(s, bg_path)
            html_file = OUT / f"slide_{s['num']:02d}.html"
            html_file.write_text(html, encoding="utf-8")
            page.goto(f"file://{html_file}")
            page.wait_for_load_state("networkidle")
            page.wait_for_timeout(300)
            png_file = OUT / f"slide_{s['num']:02d}.png"
            page.screenshot(path=str(png_file))
            paths.append(png_file)
            print(f"  PNG Slide {s['num']} -> {png_file.name}")
        browser.close()
    return paths


# ── PPTX via python-pptx ───────────────────────────────────────────────────

def render_pptx():
    from pptx import Presentation
    from pptx.util import Inches, Pt, Emu
    from pptx.dml.color import RGBColor
    from pptx.enum.text import PP_ALIGN

    SLIDE_SIZE = Inches(10)          # 10" x 10" = proporção 1:1
    BLUE = RGBColor(0x00, 0x80, 0xFF)
    GOLD = RGBColor(0xC9, 0xA2, 0x27)
    WHITE = RGBColor(0xFF, 0xFF, 0xFF)
    INK = RGBColor(0x1A, 0x1A, 0x1A)
    GRAY = RGBColor(0x55, 0x55, 0x55)
    DARK_BG = RGBColor(0x0D, 0x11, 0x17)

    prs = Presentation()
    prs.slide_width = SLIDE_SIZE
    prs.slide_height = SLIDE_SIZE

    blank_layout = prs.slide_layouts[6]  # blank

    usados = []

    for s in SLIDES:
        slide = prs.slides.add_slide(blank_layout)
        W = prs.slide_width
        H = prs.slide_height

        dark = s["dark_mode"]
        bg_path = LIB.escolher(s["bg_kw"], excluir=usados) if s["bg_kw"] else None
        if bg_path:
            usados.append(bg_path)

        # ── fundo ──
        if bg_path:
            pic = slide.shapes.add_picture(str(bg_path), 0, 0, W, H)
            # overlay escuro
            from pptx.util import Inches
            overlay = slide.shapes.add_shape(1, 0, 0, W, H)  # MSO_SHAPE_TYPE.RECTANGLE=1
            overlay.fill.solid()
            overlay.fill.fore_color.rgb = RGBColor(0, 0, 0)
            overlay.fill.transparency = 1.0 - s["overlay"]
            overlay.line.fill.background()
        elif s["tipo"] == "cta":
            bg = slide.shapes.add_shape(1, 0, 0, W, H)
            from pptx.dml.color import RGBColor as RC
            bg.fill.gradient()
            bg.fill.gradient_stops[0].position = 0
            bg.fill.gradient_stops[0].color.rgb = RC(0x00, 0x33, 0x99)
            bg.fill.gradient_stops[1].position = 1
            bg.fill.gradient_stops[1].color.rgb = RC(0x00, 0x80, 0xFF)
            bg.fill.gradient_angle = 315
            bg.line.fill.background()
        else:
            bg = slide.shapes.add_shape(1, 0, 0, W, H)
            bg.fill.solid()
            bg.fill.fore_color.rgb = WHITE if not dark else DARK_BG
            bg.line.fill.background()

        # ── logo + nome (top-left) ──
        MARGIN = Inches(0.67)
        LOGO_SZ = Inches(0.35)
        if BRAND_LOGO.exists():
            slide.shapes.add_picture(str(BRAND_LOGO), MARGIN, MARGIN, LOGO_SZ, LOGO_SZ)

        brand_tb = slide.shapes.add_textbox(
            MARGIN + LOGO_SZ + Inches(0.12), MARGIN + Inches(0.04),
            Inches(4), Inches(0.35)
        )
        brand_tf = brand_tb.text_frame
        brand_p = brand_tf.paragraphs[0]
        brand_p.text = "CONSTRUÇÃO CONECTADA"
        run = brand_p.runs[0]
        run.font.name = "Barlow Condensed"
        run.font.bold = True
        run.font.size = Pt(14)
        run.font.color.rgb = WHITE if dark or s["tipo"] == "cta" else INK

        # ── barra dourada ──
        bar_top = H - Inches(4.5)
        bar = slide.shapes.add_shape(1, MARGIN, bar_top, Inches(0.65), Inches(0.065))
        bar.fill.solid()
        bar.fill.fore_color.rgb = GOLD
        bar.line.fill.background()

        # ── kicker ──
        kicker_tb = slide.shapes.add_textbox(MARGIN, bar_top + Inches(0.12), W - 2 * MARGIN, Inches(0.38))
        kicker_tf = kicker_tb.text_frame
        kicker_p = kicker_tf.paragraphs[0]
        kicker_p.text = s["kicker"]
        kr = kicker_p.runs[0]
        kr.font.name = "Barlow Condensed"
        kr.font.bold = True
        kr.font.size = Pt(14)
        kr.font.color.rgb = GOLD
        kicker_p.alignment = PP_ALIGN.LEFT

        # ── headline ──
        hl_top = bar_top + Inches(0.54)
        hl_height = Inches(2.8)
        hl_tb = slide.shapes.add_textbox(MARGIN, hl_top, W - 2 * MARGIN, hl_height)
        hl_tf = hl_tb.text_frame
        hl_tf.word_wrap = True
        for i, line in enumerate(s["headline"].split("\n")):
            p = hl_tf.paragraphs[i] if i == 0 else hl_tf.add_paragraph()
            p.text = line
            r = p.runs[0] if p.runs else p.add_run()
            r.text = line
            r.font.name = "Barlow Condensed"
            r.font.bold = True
            r.font.size = Pt(48 if s["tipo"] == "quote" else 52)
            r.font.color.rgb = WHITE if dark or s["tipo"] == "cta" else INK
            if s["tipo"] == "quote":
                r.font.italic = True

        # ── body ──
        body_top = hl_top + hl_height + Inches(0.05)
        body_tb = slide.shapes.add_textbox(MARGIN, body_top, W - 2 * MARGIN, Inches(1.5))
        body_tf = body_tb.text_frame
        body_tf.word_wrap = True
        for i, line in enumerate(s["body"].split("\n")):
            p = body_tf.paragraphs[i] if i == 0 else body_tf.add_paragraph()
            r = p.add_run()
            r.text = line
            r.font.name = "Barlow Condensed"
            r.font.size = Pt(20)
            r.font.color.rgb = RGBColor(0xCC, 0xCC, 0xCC) if dark or s["tipo"] == "cta" else GRAY

        # ── fonte + número ──
        foot_top = H - Inches(0.95)
        if s["fonte"]:
            fonte_tb = slide.shapes.add_textbox(MARGIN, foot_top, Inches(5), Inches(0.3))
            fonte_p = fonte_tb.text_frame.paragraphs[0]
            fonte_p.text = s["fonte"]
            fr = fonte_p.runs[0]
            fr.font.name = "Barlow Condensed"
            fr.font.size = Pt(12)
            fr.font.color.rgb = RGBColor(0xAA, 0xAA, 0xAA) if dark else RGBColor(0x99, 0x99, 0x99)

        num_tb = slide.shapes.add_textbox(W - MARGIN - Inches(1.2), foot_top, Inches(1.2), Inches(0.3))
        num_p = num_tb.text_frame.paragraphs[0]
        num_p.text = f"0{s['num']} / 07"
        num_p.alignment = PP_ALIGN.RIGHT
        nr = num_p.runs[0]
        nr.font.name = "Barlow Condensed"
        nr.font.bold = True
        nr.font.size = Pt(13)
        nr.font.color.rgb = RGBColor(0xAA, 0xAA, 0xAA) if dark else BLUE

        print(f"  PPTX Slide {s['num']} adicionado")

    pptx_path = OUT / "moura_dubeux_carrossel.pptx"
    prs.save(str(pptx_path))
    return pptx_path


# ── legenda ────────────────────────────────────────────────────────────────

LEGENDA = """Moura Dubeux × Construção Conectada — quando liderança encontra dados.

O mercado da construção civil mudou. Margens apertadas e escassez de mão de obra exigem controle rigoroso. A recente reportagem do Metro Quadrado mostrando Diego Villar, CEO da Moura Dubeux, focando tempo no canteiro de obras prova uma coisa: a excelência executiva começa na linha de frente.

Mas a pergunta para todo o mercado é: como escalar o tempo da liderança?

Para empresas que já dominam o BIM, a resposta é clara: Planejamento 4D. É a evolução natural — integra cronograma ao modelo visual e cria uma "sala de controle digital" que antecipa erros antes que aconteçam no canteiro.

Nossa missão é ser o parceiro estratégico que viabiliza essa transição, seja para gigantes do mercado ou para construtoras em ascensão que querem jogar no mesmo nível.

Deslize para entender a estratégia.

Parabéns à equipe da Moura Dubeux pela visão de liderança. Se o próximo passo for escalar o controle via 4D, estamos prontos para essa conversa.

E se a sua construtora também precisa parar de apagar incêndios e começar a antecipar resultados — o link está na bio.

#ConstruçãoCivil #BIM #Planejamento4D #MouraDubeux #ConstruçãoConectada #GestãoDeObras #Inovação #ConTech"""


if __name__ == "__main__":
    print(f"\nGerando carrossel em: {OUT}\n")

    print("► PNG (Instagram 1080x1080)...")
    pngs = render_pngs()

    print("\n► PPTX (Google Slides / Keynote / PowerPoint)...")
    pptx_path = render_pptx()

    legenda_path = OUT / "LEGENDA_INSTAGRAM.txt"
    legenda_path.write_text(LEGENDA, encoding="utf-8")

    # Copia para Desktop
    import shutil
    desktop = Path.home() / "Desktop" / "CC-Carrosseis" / SLUG
    if desktop.parent.exists():
        shutil.copytree(OUT, desktop, dirs_exist_ok=True)
        print(f"\n✓ Copiado para Desktop: {desktop}")

    print(f"\n{'='*60}")
    print(f"Entregues em: {OUT}")
    print(f"  {len(pngs)} PNGs prontos para Instagram")
    print(f"  1 PPTX editável: {pptx_path.name}")
    print(f"  Legenda: LEGENDA_INSTAGRAM.txt")
    print(f"\nPara re-exportar PNGs após editar no Google Slides:")
    print(f"  Arquivo → Fazer download → PNG (slide por slide)")
    print(f"{'='*60}\n")
