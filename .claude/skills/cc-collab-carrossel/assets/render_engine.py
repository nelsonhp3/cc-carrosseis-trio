#!/usr/bin/env python3
"""
Motor de render do carrossel CC x Reportagem/Collab.

Gera slides 1080x1080 em HTML/CSS via Playwright, com:
- logo real da CC (não texto placeholder)
- screenshots reais de produto embutidos via base64
- biblioteca de imagens de fundo (background_library.py) lida de uma pasta
- icones SVG inline (sem emoji)
- paleta fixa: branco/azul/dourado, nunca vermelho

Uso tipico: ver assets/exemplo_uso.py
"""
import base64
from pathlib import Path
from playwright.sync_api import sync_playwright

SKILL_DIR = Path(__file__).parent.parent
FONTS_DIR = SKILL_DIR / "assets" / "fonts"
BRAND_DIR = SKILL_DIR / "assets" / "brand"

# Procura a pasta imagens-fundo no projeto pai (cc-carrosseis-trio/assets/imagens-fundo)
# antes de cair no fallback interno da skill. Portavel: funciona no local e na nuvem
# desde que o projeto esteja montado na mesma estrutura.
_PROJECT_ROOT = SKILL_DIR.parent.parent  # .claude/skills/<skill> -> projeto raiz
_IMAGENS_FUNDO = _PROJECT_ROOT / "assets" / "imagens-fundo"
DEFAULT_BACKGROUNDS_DIR = _IMAGENS_FUNDO if _IMAGENS_FUNDO.exists() else SKILL_DIR / "assets" / "backgrounds"


def b64(path):
    return base64.b64encode(Path(path).read_bytes()).decode()


def _css_base():
    return f"""
@font-face {{ font-family:'Barlow'; src:url('file://{FONTS_DIR}/BarlowCondensed-SemiBold.ttf'); font-weight:700; }}
@font-face {{ font-family:'Barlow'; src:url('file://{FONTS_DIR}/BarlowCondensed-SemiBold.ttf'); font-weight:600; }}
@font-face {{ font-family:'Barlow'; src:url('file://{FONTS_DIR}/BarlowCondensed-Regular.ttf'); font-weight:400; }}
:root{{
  --blue:#0080ff; --blue-dark:#0050cc; --gold:#c9a227;
  --ink:#1a1a1a; --gray:#6b6b6b; --line:#e4e4e4; --bg:#ffffff;
}}
*{{margin:0;padding:0;box-sizing:border-box;}}
body{{width:1080px;height:1080px;font-family:'Barlow',sans-serif;background:var(--bg);position:relative;overflow:hidden;}}
.frame{{width:1080px;height:1080px;position:relative;display:flex;flex-direction:column;}}
.badge{{position:absolute;top:56px;left:56px;display:flex;align-items:center;gap:14px;z-index:5;}}
.badge img{{width:34px;height:34px;}}
.badge span{{font-weight:700;font-size:20px;letter-spacing:1px;color:var(--ink);}}
.badge span.on-dark{{color:#fff;}}
"""


# ---------------------------------------------------------------------------
# Icones (SVG inline, nunca emoji)
# ---------------------------------------------------------------------------
ICONS = {
    "clock": '<svg width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="#0080ff" stroke-width="1.6"><circle cx="12" cy="12" r="9.5"/><path d="M12 7v5l3.5 2"/></svg>',
    "trend": '<svg width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="#c9a227" stroke-width="1.6"><path d="M3 17l5-5 4 4 8-9"/><path d="M14 7h6v6"/></svg>',
    "layers": '<svg width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="#0080ff" stroke-width="1.6"><path d="M12 2 2 7l10 5 10-5-10-5z"/><path d="M2 12l10 5 10-5"/><path d="M2 17l10 5 10-5"/></svg>',
    "partnership": '<svg width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="#0080ff" stroke-width="1.6"><circle cx="8.5" cy="12" r="6"/><circle cx="15.5" cy="12" r="6" stroke="#c9a227"/></svg>',
    "arrow": '<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2"><path d="M5 12h14"/><path d="M13 6l6 6-6 6"/></svg>',
    "scale": '<svg width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="#0080ff" stroke-width="1.6"><path d="M12 3v18"/><path d="M5 7h14"/><path d="M5 7l-2 7h6l-2-7z"/><path d="M19 7l-2 7h6l-2-7z"/></svg>',
    "model3d": '<svg width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="#0080ff" stroke-width="1.6"><path d="M12 2 3 7v10l9 5 9-5V7z"/><path d="M3 7l9 5 9-5"/><path d="M12 12v10"/></svg>',
}


def pixel_pattern(seed=7):
    """Grade de pixels dissolvendo (eco do logo CC). Preenche espaco vazio, nunca deixa area morta."""
    import random
    random.seed(seed)
    dots = ""
    cols, rows = 9, 5
    for r in range(rows):
        for c in range(cols):
            if random.random() < (0.15 + c * 0.09):
                x, y = c * 22, r * 22
                size = 8 if random.random() > 0.3 else 5
                color = "#0080ff" if random.random() > 0.25 else "#c9a227"
                op = round(random.uniform(0.5, 1.0), 2)
                dots += f'<rect x="{x}" y="{y}" width="{size}" height="{size}" fill="{color}" opacity="{op}"/>'
    return f'<svg width="220" height="130" style="position:absolute;top:64px;right:56px;" viewBox="0 0 200 110">{dots}</svg>'


class CarrosselBuilder:
    """
    Constroi um carrossel slide a slide e renderiza em PNG 1080x1080 via Playwright.

    logo_path: caminho da logo real (PNG). Default: assets/brand/cc_logo.png desta skill.
    backgrounds_dir: pasta de imagens de fundo (ver background_library.py). Opcional.
    out_dir: pasta de saida dos .png/.html
    """

    def __init__(self, out_dir, logo_path=None, backgrounds_dir=None, brand_label="CONSTRUÇÃO CONECTADA"):
        self.out_dir = Path(out_dir).resolve()
        self.out_dir.mkdir(parents=True, exist_ok=True)
        self.logo_path = Path(logo_path) if logo_path else (BRAND_DIR / "cc_logo.png")
        self.logo_b64 = b64(self.logo_path)
        self.backgrounds_dir = Path(backgrounds_dir) if backgrounds_dir else DEFAULT_BACKGROUNDS_DIR
        self.brand_label = brand_label
        self.slides = []  # lista de (nome, html_body)

    # -- componentes reaproveitaveis -----------------------------------

    def _badge(self, on_dark=False):
        cls = "on-dark" if on_dark else ""
        filt = "filter:brightness(0) invert(1);" if on_dark else ""
        return (
            f'<div class="badge"><img src="data:image/png;base64,{self.logo_b64}" style="{filt}"/>'
            f'<span class="{cls}">{self.brand_label}</span></div>'
        )

    def add_slide_capa(self, headline, subheadline, fonte, num="01/07"):
        body = f"""
<div class="frame" style="justify-content:space-between;padding:56px;">
  {self._badge()}
  {pixel_pattern()}
  <div style="flex:1;display:flex;flex-direction:column;justify-content:center;">
    <div style="width:64px;height:6px;background:var(--gold);margin-bottom:28px;"></div>
    <div style="font-size:78px;font-weight:700;line-height:1.04;color:var(--ink);max-width:880px;">{headline}</div>
    <div style="font-size:32px;font-weight:400;color:var(--gray);margin-top:24px;max-width:760px;">{subheadline}</div>
  </div>
  <div style="display:flex;justify-content:space-between;align-items:flex-end;">
    <div style="font-size:18px;color:var(--gray);">{fonte}</div>
    <div style="font-size:18px;font-weight:600;color:var(--blue-dark);">{num}</div>
  </div>
</div>"""
        self.slides.append(("capa", body))

    def add_slide_texto(self, kicker, headline, apoio, fonte, num):
        body = f"""
<div class="frame" style="padding:56px;justify-content:space-between;">
  {self._badge()}
  {pixel_pattern()}
  <div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:32px;">
    <div style="font-size:22px;font-weight:600;color:var(--blue-dark);letter-spacing:1px;">{kicker}</div>
    <div style="font-size:50px;font-weight:700;line-height:1.18;color:var(--ink);max-width:920px;">{headline}</div>
    <div style="display:flex;align-items:center;gap:20px;border-left:4px solid var(--gold);padding-left:24px;margin-top:8px;">
      <div style="font-size:28px;font-weight:600;color:var(--gray);line-height:1.4;max-width:760px;">{apoio}</div>
    </div>
  </div>
  <div style="display:flex;justify-content:space-between;align-items:flex-end;">
    <div style="font-size:18px;color:var(--gray);">{fonte}</div>
    <div style="font-size:18px;font-weight:600;color:var(--blue-dark);">{num}</div>
  </div>
</div>"""
        self.slides.append(("texto", body))

    def add_slide_visual(self, image_path, kicker, headline, legenda, num):
        """Slide com screenshot/foto real ocupando ~63% da area (regra: imagem real, nunca placeholder)."""
        img_b64 = b64(image_path)
        body = f"""
<div class="frame">
  <div style="width:100%;height:680px;min-height:680px;flex-shrink:0;overflow:hidden;position:relative;background:#0a1628;">
    <img src="data:image/png;base64,{img_b64}" style="width:100%;height:100%;object-fit:cover;object-position:center top;"/>
    {self._badge(on_dark=True)}
  </div>
  <div style="flex:1;padding:48px 56px;display:flex;flex-direction:column;justify-content:space-between;">
    <div>
      <div style="font-size:22px;font-weight:600;color:var(--blue-dark);letter-spacing:1px;margin-bottom:14px;">{kicker}</div>
      <div style="font-size:36px;font-weight:700;color:var(--ink);line-height:1.25;max-width:920px;">{headline}</div>
    </div>
    <div style="display:flex;justify-content:space-between;align-items:flex-end;">
      <div style="font-size:18px;color:var(--gray);">{legenda}</div>
      <div style="font-size:18px;font-weight:600;color:var(--blue-dark);">{num}</div>
    </div>
  </div>
</div>"""
        self.slides.append(("visual", body))

    def add_slide_metricas(self, kicker, metricas, conclusao, fonte, num):
        """metricas: lista de dicts {valor, label, cor (blue|gold), icone}."""
        cards = ""
        for m in metricas:
            cor_var = "var(--blue)" if m.get("cor", "blue") == "blue" else "var(--gold)"
            icone = ICONS.get(m.get("icone", "trend"), ICONS["trend"])
            cards += f"""
      <div style="flex:1;background:#f7f9fc;border:1px solid var(--line);border-radius:16px;padding:40px;">
        {icone}
        <div style="font-size:64px;font-weight:700;color:{cor_var};margin-top:18px;">{m['valor']}</div>
        <div style="font-size:24px;color:var(--gray);font-weight:600;margin-top:8px;">{m['label']}</div>
      </div>"""
        body = f"""
<div class="frame" style="padding:56px;justify-content:space-between;">
  {self._badge()}
  {pixel_pattern()}
  <div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:18px;">
    <div style="font-size:22px;font-weight:600;color:var(--blue-dark);letter-spacing:1px;margin-bottom:10px;">{kicker}</div>
    <div style="display:flex;gap:40px;">{cards}</div>
    <div style="font-size:26px;color:var(--ink);font-weight:600;margin-top:20px;max-width:880px;">{conclusao}</div>
  </div>
  <div style="display:flex;justify-content:space-between;align-items:flex-end;">
    <div style="font-size:18px;color:var(--gray);">{fonte}</div>
    <div style="font-size:18px;font-weight:600;color:var(--blue-dark);">{num}</div>
  </div>
</div>"""
        self.slides.append(("metricas", body))

    def add_slide_convite(self, headline, apoio, rodape, num, icone="partnership"):
        body = f"""
<div class="frame" style="padding:56px;justify-content:space-between;">
  {self._badge()}
  {pixel_pattern()}
  <div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:28px;">
    {ICONS.get(icone, ICONS['partnership'])}
    <div style="font-size:50px;font-weight:700;color:var(--ink);line-height:1.2;max-width:900px;">{headline}</div>
    <div style="font-size:28px;color:var(--gray);font-weight:600;max-width:820px;line-height:1.4;">{apoio}</div>
  </div>
  <div style="display:flex;justify-content:space-between;align-items:flex-end;">
    <div style="font-size:18px;color:var(--gray);">{rodape}</div>
    <div style="font-size:18px;font-weight:600;color:var(--blue-dark);">{num}</div>
  </div>
</div>"""
        self.slides.append(("convite", body))

    def add_slide_cta(self, headline, botao_texto, site, num="07/07"):
        body = f"""
<div class="frame" style="padding:56px;justify-content:space-between;background:linear-gradient(135deg,#0050cc 0%,#0080ff 100%);">
  {self._badge(on_dark=True)}
  <div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:28px;">
    <div style="font-size:60px;font-weight:700;color:#fff;line-height:1.15;max-width:880px;">{headline}</div>
    <div style="display:flex;align-items:center;gap:16px;background:rgba(255,255,255,0.12);border-radius:14px;padding:22px 28px;width:fit-content;">
      <span style="font-size:26px;font-weight:600;color:#fff;">{botao_texto}</span>
      {ICONS['arrow']}
    </div>
  </div>
  <div style="display:flex;justify-content:space-between;align-items:flex-end;">
    <div style="font-size:18px;color:rgba(255,255,255,0.8);">{site}</div>
    <div style="font-size:18px;font-weight:600;color:#fff;">{num}</div>
  </div>
</div>"""
        self.slides.append(("cta", body))

    # -- render ----------------------------------------------------------

    def render_all(self, name_prefix="slide"):
        css = _css_base()
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 1080, "height": 1080})
            paths = []
            for i, (kind, body) in enumerate(self.slides, 1):
                html = f"<html><head><meta charset='utf-8'><style>{css}</style></head><body>{body}</body></html>"
                html_path = self.out_dir / f"{name_prefix}_{i:02d}_{kind}.html"
                html_path.write_text(html, encoding="utf-8")
                page.goto(f"file://{html_path}")
                page.wait_for_load_state("networkidle")
                page.wait_for_timeout(250)
                png_path = self.out_dir / f"{name_prefix}_{i:02d}.png"
                page.screenshot(path=str(png_path))
                paths.append(png_path)
                print(f"Slide {i} ({kind}) -> {png_path.name}")
            browser.close()
        return paths
