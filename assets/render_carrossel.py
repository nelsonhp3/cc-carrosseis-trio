#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CC Carrosséis Trio — Render Engine (brand book GVC)
====================================================
Gera os PNGs dos slides de um lote de carrosséis da Construção Conectada.

Uso:
    python3 render_carrossel.py spec.json /caminho/saida

Recebe um spec JSON descrevendo o lote (3 carrosséis x 5 slides) e
desenha cada slide no padrão visual GVC:
  - fundo escuro (paleta por carrossel)
  - grid de linhas finas como textura
  - acento lateral vertical 8px (esquerda) + barra inferior 8px
  - acento #00a0ff presente em todo slide (DNA da marca)
  - badge de plano (pill) no canto inferior direito
  - assinatura CONSTRUÇÃO CONECTADA + @ no rodapé
  - tipografia por função (headline Barlow / corpo Jura / tag JetBrainsMono)

NUNCA usa: vermelho, triângulo de alarme, fundo branco, gradiente pesado.
"""
import json, os, sys, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps

W, H = 1080, 1350                      # formato 4:5 Instagram
MARGIN = 96
ACCENT_BLUE = "#00a0ff"                # DNA da marca — sempre presente
FONTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
SHOTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "screenshots")
FOUNDER_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "founder")

# ---------- paletas (alinhadas ao cc-brand.md) ----------
PALETTES = {
    "navy": {   # Campanha 01 — Godin / governança
        "bg": "#001e78", "bg2": "#001550", "accent": "#00a0ff",
        "mid": "#185FA5", "border": "#0C447C",
        "text": "#E6F1FB", "text_sec": "#85B7EB", "grid": "#0C447C",
    },
    "teal": {   # Campanha 02 — Sutherland / controle-prazo
        "bg": "#04342C", "bg2": "#022019", "accent": "#1D9E75",
        "mid": "#0F6E56", "border": "#085041",
        "text": "#E1F5EE", "text_sec": "#9FE1CB", "grid": "#085041",
    },
    "amber": {  # Campanha 04 — Williams / captação-board
        "bg": "#412402", "bg2": "#2A1701", "accent": "#EF9F27",
        "mid": "#854F0B", "border": "#633806",
        "text": "#FAEEDA", "text_sec": "#FAC775", "grid": "#633806",
    },
    "purple": { # Campanha 03 — Schwartz / sistema-técnico
        "bg": "#26215C", "bg2": "#181440", "accent": "#7F77DD",
        "mid": "#534AB7", "border": "#3C3489",
        "text": "#EEEDFE", "text_sec": "#CECBF6", "grid": "#3C3489",
    },
}

def F(name, size):
    return ImageFont.truetype(os.path.join(FONTS_DIR, name), size)

def fonts():
    return {
        "head":  lambda s: F("BarlowCondensed-SemiBold.ttf", s),
        "head_l":lambda s: F("BarlowCondensed-Light.ttf", s),
        "head_r":lambda s: F("BarlowCondensed-Regular.ttf", s),
        "body":  lambda s: F("Jura-Variable.ttf", s),
        "tag":   lambda s: F("JetBrainsMono-Variable.ttf", s),
    }

def hx(c):
    c = c.lstrip("#"); return tuple(int(c[i:i+2], 16) for i in (0, 2, 4))

def mix(c1, c2, t):
    a, b = hx(c1), hx(c2)
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

# ---------- text helpers ----------
def wrap_to_width(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if draw.textlength(test, font=font) <= max_w:
            cur = test
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def draw_multiline(draw, xy, lines, font, fill, leading=1.12, align="left",
                   max_w=None, highlight=None, hi_fill=None):
    x, y = xy
    asc, desc = font.getmetrics()
    lh = int((asc + desc) * leading)
    for ln in lines:
        lw = draw.textlength(ln, font=font)
        if align == "center" and max_w: lx = x + (max_w - lw) / 2
        elif align == "right" and max_w: lx = x + (max_w - lw)
        else: lx = x
        # highlight de uma palavra/trecho em cor de acento
        if highlight and highlight in ln:
            before, _, after = ln.partition(highlight)
            cx = lx
            draw.text((cx, y), before, font=font, fill=fill)
            cx += draw.textlength(before, font=font)
            draw.text((cx, y), highlight, font=font, fill=hi_fill or fill)
            cx += draw.textlength(highlight, font=font)
            draw.text((cx, y), after, font=font, fill=fill)
        else:
            draw.text((lx, y), ln, font=font, fill=fill)
        y += lh
    return y

# ---------- compositor de fundos cinematográficos ----------
def _duotone(im, dark_hex, light_hex):
    """Mapeia a luminância da imagem para um gradiente dark->light da marca."""
    g = ImageOps.grayscale(im)
    g = ImageEnhance.Contrast(g).enhance(1.15)
    lo, hi = hx(dark_hex), hx(light_hex)
    lut = []
    for ch in range(3):
        lut += [int(lo[ch] + (hi[ch] - lo[ch]) * (i / 255)) for i in range(256)]
    return g.convert("RGB").point(lut * 1 if False else _lut3(lo, hi))

def _lut3(lo, hi):
    out = []
    for ch in range(3):
        out += [int(lo[ch] + (hi[ch] - lo[ch]) * (i / 255)) for i in range(256)]
    return out

def _fit_cover(im, w, h):
    sc = max(w / im.width, h / im.height)
    im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
    l = (im.width - w) // 2; t = (im.height - h) // 2
    return im.crop((l, t, l + w, t + h))

def _vignette(img, strength=140):
    mask = Image.new("L", img.size, 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([-W * 0.25, -H * 0.18, W * 1.25, H * 1.18], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(160))
    dark = Image.new("RGB", img.size, (0, 0, 0))
    return Image.composite(img, dark, mask.point(lambda v: min(255, v + (255 - strength))))

def _scanlines(d, pal, step=44):
    g = mix(pal["bg"], pal["accent"], 0.20)
    for gy in range(0, H + 1, step):
        d.line([(0, gy), (W, gy)], fill=g, width=1)

def background(pal, treatment=None, image_path=None):
    """Gera o fundo do slide.
    - Sem imagem: fundo geométrico rico (vinheta + grid + skyline sutil).
    - Com imagem + treatment: aplica tratamento cinematográfico de marca."""
    base = Image.new("RGB", (W, H), hx(pal["bg"]))
    if image_path and os.path.exists(image_path):
        src = Image.open(image_path).convert("RGB")
        # crop levemente para baixo p/ evitar a barra de UI do topo dos screenshots
        cw, ch = src.width, int(src.height * 0.86)
        src = src.crop((0, src.height - ch, cw, src.height))
        src = _fit_cover(src, W, H)
        if treatment == "split_duotone":
            # esquerda = duotone de marca (virtual), direita = foto realista (real)
            duo = _duotone(src, pal["bg"], pal["accent"])
            comp = src.copy()
            comp.paste(duo.crop((0, 0, W // 2, H)), (0, 0))
            # linha de costura em acento
            cd = ImageDraw.Draw(comp)
            cd.line([(W // 2, 0), (W // 2, H)], fill=hx(pal["accent"]), width=3)
            base = comp
        elif treatment == "scan_overlay":
            duo = _duotone(src, pal["bg"], pal["text_sec"])
            base = Image.blend(src, duo, 0.55)
            d = ImageDraw.Draw(base); _scanlines(d, pal)
        elif treatment == "cinematic_depth":
            blurred = src.filter(ImageFilter.GaussianBlur(3))
            base = Image.blend(src, blurred, 0.35)
            base = ImageEnhance.Color(base).enhance(0.85)
        else:
            base = _duotone(src, pal["bg"], pal["accent"])
        # escurecer para leitura do texto + vinheta
        base = ImageEnhance.Brightness(base).enhance(0.48)
        base = _vignette(base, strength=100)
    else:
        # fundo geométrico rico (sem imagem): gradiente + skyline + grid + vinheta
        top = Image.new("RGB", (W, H), hx(pal["bg2"]))
        mask = Image.new("L", (W, H), 0); md = ImageDraw.Draw(mask)
        for yy in range(H):
            md.line([(0, yy), (W, yy)], fill=int(150 * (yy / H)))
        base = Image.composite(top, base, mask)
        ld = ImageDraw.Draw(base)
        motif_grid_building(ld, pal, W // 2, int(H * 0.72), scale=1.15)
        base = ImageEnhance.Brightness(base).enhance(0.9)
        base = _vignette(base, strength=170)
        d = ImageDraw.Draw(base)
        g = mix(pal["bg"], pal["grid"], 0.5)
        for gx in range(0, W + 1, 90): d.line([(gx, 0), (gx, H)], fill=g, width=1)
        for gy in range(0, H + 1, 90): d.line([(0, gy), (W, gy)], fill=g, width=1)
    return base, ImageDraw.Draw(base)

# ---------- chrome (elementos fixos da marca) ----------
def base_canvas(pal):
    img = Image.new("RGB", (W, H), hx(pal["bg"]))
    d = ImageDraw.Draw(img)
    # leve vinheta vertical (sutil, sem gradiente pesado)
    top = Image.new("RGB", (W, H), hx(pal["bg2"]))
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    for yy in range(H):
        md.line([(0, yy), (W, yy)], fill=int(120 * (yy / H)))
    img = Image.composite(top, img, mask)
    d = ImageDraw.Draw(img)
    # grid de linhas finas (textura)
    g = mix(pal["bg"], pal["grid"], 0.5)
    step = 90
    for gx in range(0, W + 1, step):
        d.line([(gx, 0), (gx, H)], fill=g, width=1)
    for gy in range(0, H + 1, step):
        d.line([(0, gy), (W, gy)], fill=g, width=1)
    return img, d

def chrome(d, pal, plan, idx, total, authorline):
    # acento lateral esquerdo 8px
    d.rectangle([0, 0, 8, H], fill=hx(pal["accent"]))
    # barra inferior 8px
    d.rectangle([0, H - 8, W, H], fill=hx(pal["accent"]))
    fs = fonts()
    # assinatura inferior esquerda
    sig = fs["tag"](22)
    d.text((MARGIN, H - 66), "CONSTRUÇÃO CONECTADA", font=sig, fill=hx(pal["text_sec"]))
    d.text((MARGIN, H - 40), "@construcaoconectada", font=sig, fill=mix(pal["bg"], pal["text"], 0.5))
    # badge de plano (pill) inferior direito
    if plan:
        bf = fs["tag"](24)
        label = plan.upper()
        tw = d.textlength(label, font=bf)
        pad = 22
        bx2 = W - MARGIN; bx1 = bx2 - tw - pad * 2
        by2 = H - 40; by1 = by2 - 44
        d.rounded_rectangle([bx1, by1, bx2, by2], radius=22,
                            outline=hx(pal["accent"]), width=2)
        d.text((bx1 + pad, by1 + 8), label, font=bf, fill=hx(pal["accent"]))
    # contador de slide (canto superior direito) — tag técnica
    cf = fs["tag"](22)
    cnt = f"{idx:02d} / {total:02d}"
    cw = d.textlength(cnt, font=cf)
    d.text((W - MARGIN - cw, MARGIN - 30), cnt, font=cf, fill=hx(pal["text_sec"]))
    # tag de autor/camada (canto superior esquerdo)
    if authorline:
        d.text((MARGIN, MARGIN - 30), authorline.upper(), font=cf, fill=hx(pal["text_sec"]))

# ---------- motifs (conceito visual por tipo de slide) ----------
def motif_grid_building(d, pal, cx, cy, scale=1.0):
    """Silhueta de torres em wireframe — recomendado pelo brand book."""
    a = hx(pal["accent"]); s = hx(pal["text_sec"])
    base_y = cy + int(220 * scale)
    towers = [(-260, 360, 150), (-90, 520, 170), (110, 300, 160), (300, 440, 150)]
    for ox, hgt, wdt in towers:
        x1 = cx + int(ox * scale); x2 = x1 + int(wdt * scale)
        y1 = base_y - int(hgt * scale)
        col = s if (ox % 2 == 0) else a
        d.rectangle([x1, y1, x2, base_y], outline=col, width=2)
        floors = max(3, int(hgt / 46))
        for f in range(1, floors):
            fy = base_y - int(hgt * scale) * f // floors
            d.line([(x1, fy), (x2, fy)], fill=mix(pal["bg"], pal["grid"], 0.8), width=1)
        # janelas acesas (acento)
        for r in range(2):
            wy = y1 + 30 + r * 70
            d.rectangle([x1 + 18, wy, x1 + 40, wy + 26], fill=a)

def motif_dataflow(d, pal, cx, cy):
    """Excel/planilha -> 3D ligados por fluxos de fibra ótica."""
    a = hx(pal["accent"]); t = hx(pal["text"]); sec = hx(pal["text_sec"])
    # planilha esquerda
    gx, gy = cx - 380, cy - 130
    cellw, cellh, cols, rows = 78, 44, 3, 6
    d.rectangle([gx, gy, gx + cellw * cols, gy + cellh * rows], outline=sec, width=2)
    for c in range(1, cols):
        d.line([(gx + c * cellw, gy), (gx + c * cellw, gy + cellh * rows)], fill=sec, width=1)
    for r in range(1, rows):
        d.line([(gx, gy + r * cellh), (gx + cellw * cols, gy + r * cellh)], fill=sec, width=1)
    # uma célula viva em acento
    d.rectangle([gx + cellw, gy + 2 * cellh, gx + 2 * cellw, gy + 3 * cellh], fill=a)
    # cubo 3D direita
    bx, by = cx + 230, cy - 40
    sz = 130
    front = [(bx, by), (bx + sz, by), (bx + sz, by + sz), (bx, by + sz)]
    d.polygon(front, outline=a, width=3)
    off = 60
    d.polygon([(bx, by), (bx + off, by - off), (bx + sz + off, by - off), (bx + sz, by)],
              outline=a, width=2)
    d.polygon([(bx + sz, by), (bx + sz + off, by - off),
               (bx + sz + off, by + sz - off), (bx + sz, by + sz)], outline=a, width=2)
    # fluxos conectando
    for i in range(3):
        sy = gy + (i + 1) * cellh + 20
        d.line([(gx + cellw * cols, sy), (bx, by + 30 + i * 30)], fill=a, width=2)
        d.ellipse([gx + cellw * cols - 5, sy - 5, gx + cellw * cols + 5, sy + 5], fill=a)

def motif_4d_gantt(d, pal, cx, cy):
    """Gantt fundindo com estrutura 3D (simulação 4D)."""
    a = hx(pal["accent"]); sec = hx(pal["text_sec"])
    gx, gy = cx - 380, cy - 150
    rows = 6; rh = 46; full = 720
    for r in range(rows):
        y = gy + r * rh
        d.line([(gx, y), (gx + full, y)], fill=mix(pal["bg"], pal["grid"], 0.8), width=1)
        bx1 = gx + 40 + r * 38
        bw = 150 + (r % 3) * 70
        col = a if r % 2 == 0 else sec
        d.rounded_rectangle([bx1, y + 8, bx1 + bw, y + rh - 12], radius=6, fill=col)
    # marcador "semana atual"
    wk = gx + 300
    d.line([(wk, gy - 20), (wk, gy + rows * rh + 10)], fill=a, width=3)
    d.polygon([(wk - 10, gy - 20), (wk + 10, gy - 20), (wk, gy - 4)], fill=a)

def motif_esg_dashboard(d, pal, cx, cy):
    """Dashboard ESG — carbono incorporado + resíduos (mockup)."""
    a = hx(pal["accent"]); sec = hx(pal["text_sec"]); t = hx(pal["text"])
    px, py, pw, ph = cx - 400, cy - 200, 800, 420
    d.rounded_rectangle([px, py, px + pw, py + ph], radius=16, outline=sec, width=2)
    d.rectangle([px, py, px + pw, py + 50], fill=mix(pal["bg"], pal["mid"], 0.5))
    fs = fonts(); hf = fs["tag"](22)
    d.text((px + 20, py + 14), "CC · DASHBOARD ESG", font=hf, fill=t)
    # gráfico de barras (carbono por fase) — ascendente controlado
    bx = px + 40; by = py + ph - 50
    vals = [60, 95, 140, 110, 175, 150]
    for i, v in enumerate(vals):
        x1 = bx + i * 70
        col = a if i == len(vals) - 1 else sec
        d.rectangle([x1, by - v, x1 + 44, by], fill=col)
    # cartões de métrica à direita
    mx = px + 500
    fills = [0.8, 0.6, 1.0]
    for j, lab in enumerate(["CO2 INCORP.", "RESIDUOS", "CREDITO VERDE"]):
        cy2 = py + 70 + j * 110
        d.rounded_rectangle([mx, cy2, px + pw - 30, cy2 + 90], radius=10,
                            outline=mix(pal["bg"], pal["grid"], 0.9), width=1)
        d.text((mx + 16, cy2 + 14), lab, font=fs["tag"](20), fill=sec)
        # mini barra de progresso desenhada (sem glifos)
        bx1 = mx + 16; bx2 = px + pw - 46; bw = bx2 - bx1
        by1 = cy2 + 52; by2 = by1 + 18
        d.rounded_rectangle([bx1, by1, bx2, by2], radius=9,
                            outline=mix(pal["bg"], pal["grid"], 0.9), width=1)
        d.rounded_rectangle([bx1, by1, bx1 + int(bw * fills[j]), by2], radius=9, fill=a)

def motif_costmatrix(d, pal, cx, cy):
    """Elemento 3D selecionado -> linha de custo acende (mockup quantitativo)."""
    a = hx(pal["accent"]); sec = hx(pal["text_sec"]); t = hx(pal["text"])
    # viewport 3D esquerda
    vx, vy, vw, vh = cx - 410, cy - 190, 380, 400
    d.rounded_rectangle([vx, vy, vx + vw, vy + vh], radius=14, outline=sec, width=2)
    # pilar destacado
    pcx = vx + vw // 2
    d.rectangle([pcx - 30, vy + 70, pcx + 30, vy + vh - 50], outline=a, width=3)
    d.rectangle([pcx - 30, vy + 70, pcx + 30, vy + 150], fill=mix(pal["bg"], pal["accent"], 0.35))
    # tabela de custo direita
    tx, ty, tw = cx + 20, cy - 190, 410
    rows = ["VIGA V-204", "CONCRETO fck30", "AÇO CA-50", "FORMA", "TOTAL"]
    for i, r in enumerate(rows):
        ry = ty + i * 76
        live = (i == 0 or i == len(rows) - 1)
        d.rounded_rectangle([tx, ry, tx + tw, ry + 60], radius=8,
                            outline=(a if live else sec), width=2 if live else 1)
        d.text((tx + 18, ry + 16), r, font=fonts()["tag"](24),
               fill=(a if live else t))
    # linha conectando pilar->tabela
    d.line([(pcx + 30, vy + 110), (tx, ty + 30)], fill=a, width=2)

def rounded_image(im, radius):
    """Aplica cantos arredondados a uma imagem RGB, retorna RGBA."""
    im = im.convert("RGB")
    mask = Image.new("L", im.size, 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle([0, 0, im.size[0], im.size[1]], radius=radius, fill=255)
    out = Image.new("RGBA", im.size)
    out.paste(im, (0, 0))
    out.putalpha(mask)
    return out

def window_frame(img, pal, shot_path, box, title="CONSTRUÇÃO CONECTADA"):
    """Desenha um screenshot real dentro de uma moldura de janela on-brand.
    box = (x, y, w, h) da janela completa (inclui barra de título).
    img deve ser RGBA."""
    x, y, w, h = box
    a = hx(pal["accent"]); sec = hx(pal["text_sec"])
    bar_h = 46
    # sombra discreta
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    shd = ImageDraw.Draw(sh)
    shd.rounded_rectangle([x + 6, y + 10, x + w + 6, y + h + 10], radius=18,
                          fill=(0, 0, 0, 80))
    img.alpha_composite(sh)
    d = ImageDraw.Draw(img)
    # corpo + barra de título
    d.rounded_rectangle([x, y, x + w, y + h], radius=16, fill=mix(pal["bg"], "#000000", 0.18))
    d.rounded_rectangle([x, y, x + w, y + bar_h + 10], radius=16,
                        fill=mix(pal["bg"], pal["mid"], 0.55))
    d.rectangle([x, y + bar_h - 6, x + w, y + bar_h + 10],
                fill=mix(pal["bg"], pal["mid"], 0.55))
    for i, c in enumerate([sec, sec, a]):
        d.ellipse([x + 18 + i * 22, y + 16, x + 32 + i * 22, y + 30], fill=c)
    tf = F("JetBrainsMono-Variable.ttf", 20)
    d.text((x + 100, y + 14), title, font=tf, fill=hx(pal["text_sec"]))
    # screenshot recortado/escalado
    shot = Image.open(shot_path).convert("RGB")
    iw, ih = w - 24, h - bar_h - 22
    sc = max(iw / shot.width, ih / shot.height)
    shot = shot.resize((max(1, int(shot.width * sc)), max(1, int(shot.height * sc))), Image.LANCZOS)
    left = max(0, (shot.width - iw) // 2)
    shot = shot.crop((left, 0, left + iw, ih))
    shot = rounded_image(shot, 8)
    img.alpha_composite(shot, (x + 12, y + bar_h + 6))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x, y, x + w, y + h], radius=16, outline=a, width=2)
    return img

MOTIFS = {
    "building": motif_grid_building,
    "dataflow": motif_dataflow,
    "gantt": motif_4d_gantt,
    "esg": motif_esg_dashboard,
    "costmatrix": motif_costmatrix,
}

# ---------- slide renderers por papel ----------
def render_founder(spec, pal):
    """Slide com foto do founder + nota de opinião. Usado no ideia-news.
    Campos: photo (arquivo em assets/founder/ ou caminho), name, role,
    kicker, headline, body, side ('left'|'right')."""
    # fundo limpo (gradiente + grid + vinheta), sem skyline para não competir com o texto
    img = Image.new("RGB", (W, H), hx(pal["bg"]))
    top = Image.new("RGB", (W, H), hx(pal["bg2"]))
    mask = Image.new("L", (W, H), 0); md = ImageDraw.Draw(mask)
    for yy in range(H):
        md.line([(0, yy), (W, yy)], fill=int(150 * (yy / H)))
    img = Image.composite(top, img, mask)
    d = ImageDraw.Draw(img)
    g = mix(pal["bg"], pal["grid"], 0.5)
    for gx in range(0, W + 1, 90): d.line([(gx, 0), (gx, H)], fill=g, width=1)
    for gy in range(0, H + 1, 90): d.line([(0, gy), (W, gy)], fill=g, width=1)
    img = _vignette(img, strength=175); d = ImageDraw.Draw(img)
    fs = fonts()
    chrome(d, pal, spec.get("plan"), spec["idx"], spec["total"], spec.get("layer"))
    side = spec.get("side", "right")
    photo = spec.get("photo")
    pw = int(W * 0.46)
    if photo:
        pp = photo if os.path.isabs(photo) else os.path.join(FOUNDER_DIR, photo)
        if os.path.exists(pp):
            ph = H
            shot = _fit_cover(Image.open(pp).convert("RGB"), pw, ph)
            # duotone suave para integrar à marca (mantém pele natural-ish via blend leve)
            duo = _duotone(shot, pal["bg"], pal["text_sec"])
            shot = Image.blend(shot, duo, 0.30)
            shot = ImageEnhance.Contrast(shot).enhance(1.05)
            px = (W - pw) if side == "right" else 0
            rgba = img.convert("RGBA")
            mask = Image.new("L", (pw, ph), 255)
            # fade na borda interna para fundir com o fundo
            md = ImageDraw.Draw(mask)
            fade = 160
            for i in range(fade):
                a = int(255 * (i / fade))
                xx = i if side == "right" else pw - 1 - i
                md.line([(xx, 0), (xx, ph)], fill=a)
            rgba.paste(shot, (px, 0), mask)
            img = rgba.convert("RGB")
            d = ImageDraw.Draw(img)
            # acento vertical na costura
            seam = px if side == "right" else px + pw
            d.line([(seam, 0), (seam, H)], fill=hx(pal["accent"]), width=3)
    # bloco de texto no lado oposto à foto
    tx = MARGIN if side == "right" else MARGIN
    tw = (W - pw - MARGIN * 2) if photo else (W - 2 * MARGIN)
    if side == "left" and photo:
        tx = pw + MARGIN
    y = 250
    if spec.get("kicker"):
        d.text((tx, y), spec["kicker"].upper(), font=fs["tag"](24),
               fill=hx(pal["accent"])); y += 50
    head = fs["head"](66)
    lines = wrap_to_width(d, spec["headline"], head, tw)
    y = draw_multiline(d, (tx, y), lines, head, hx(pal["text"]),
                       leading=1.0, highlight=spec.get("hl"),
                       hi_fill=hx(pal["accent"])) + 28
    if spec.get("body"):
        body = fs["body"](34)
        bl = wrap_to_width(d, spec["body"], body, tw)
        y = draw_multiline(d, (tx, y), bl, body, hx(pal["text_sec"]), leading=1.3) + 30
    # assinatura do founder
    if spec.get("name"):
        d.text((tx, min(y + 10, H - 220)), spec["name"], font=fs["head_r"](40),
               fill=hx(pal["text"]))
        if spec.get("title"):
            d.text((tx, min(y + 56, H - 176)), spec["title"].upper(),
                   font=fs["tag"](22), fill=hx(pal["text_sec"]))
    return img

def render_cover(spec, pal):
    bg_img = spec.get("bg_image")
    bg_path = os.path.join(SHOTS_DIR, bg_img) if bg_img and not os.path.isabs(bg_img) else bg_img
    img, d = background(pal, treatment=spec.get("bg_treatment"), image_path=bg_path)
    fs = fonts()
    chrome(d, pal, spec.get("plan"), spec["idx"], spec["total"], spec.get("layer"))
    # tag categoria
    d.text((MARGIN, 230), spec.get("kicker", "").upper(), font=fs["tag"](26),
           fill=hx(pal["accent"]))
    # headline-âncora (falácia verdadeira)
    head = fs["head"](104)
    lines = wrap_to_width(d, spec["headline"], head, W - 2 * MARGIN)
    y = 300
    draw_multiline(d, (MARGIN, y), lines, head, hx(pal["text"]),
                   leading=0.98, highlight=spec.get("hl"),
                   hi_fill=hx(pal["accent"]))
    return img

def render_body(spec, pal, big=False):
    img, d = base_canvas(pal)
    fs = fonts()
    chrome(d, pal, spec.get("plan"), spec["idx"], spec["total"], spec.get("layer"))
    y = 250
    if spec.get("kicker"):
        d.text((MARGIN, y), spec["kicker"].upper(), font=fs["tag"](26),
               fill=hx(pal["accent"])); y += 60
    # headline secundária (peso médio)
    head = fs["head_r"](76 if not big else 92)
    lines = wrap_to_width(d, spec["headline"], head, W - 2 * MARGIN)
    y = draw_multiline(d, (MARGIN, y), lines, head, hx(pal["text"]),
                       leading=1.02, highlight=spec.get("hl"),
                       hi_fill=hx(pal["accent"])) + 36
    # corpo
    if spec.get("body"):
        body = fs["body"](38)
        bl = wrap_to_width(d, spec["body"], body, W - 2 * MARGIN)
        y = draw_multiline(d, (MARGIN, y), bl, body, hx(pal["text_sec"]),
                           leading=1.3) + 30
    # motif (conceito visual)
    if spec.get("motif") in MOTIFS:
        MOTIFS[spec["motif"]](d, pal, W // 2, min(y + 250, H - 320))
    return img

def render_mockup(spec, pal):
    img, d = base_canvas(pal)
    fs = fonts()
    chrome(d, pal, spec.get("plan"), spec["idx"], spec["total"], spec.get("layer"))
    y = 230
    d.text((MARGIN, y), spec.get("kicker", "INTERFACE CC").upper(),
           font=fs["tag"](26), fill=hx(pal["accent"])); y += 50
    head = fs["head_r"](62)
    lines = wrap_to_width(d, spec["headline"], head, W - 2 * MARGIN)
    y = draw_multiline(d, (MARGIN, y), lines, head, hx(pal["text"]), leading=1.04) + 24
    shot = spec.get("shot")
    if shot:
        shot_path = os.path.join(SHOTS_DIR, shot)
        # janela com screenshot real (16:9 aprox.)
        ww = W - 2 * MARGIN
        wh = int(ww * 0.52) + 46
        box = (MARGIN, y, ww, wh)
        rgba = img.convert("RGBA")
        rgba = window_frame(rgba, pal, shot_path, box,
                            title=spec.get("frame_title", "CONSTRUÇÃO CONECTADA · CC"))
        img = rgba.convert("RGB")
        d = ImageDraw.Draw(img)
        cap_y = y + wh + 26
    else:
        MOTIFS.get(spec.get("motif"), motif_costmatrix)(d, pal, W // 2, y + 250)
        cap_y = None
    # caption
    if spec.get("body"):
        body = fs["body"](33)
        bl = wrap_to_width(d, spec["body"], body, W - 2 * MARGIN)
        if cap_y is None:
            n = len(bl); asc, desc = body.getmetrics()
            cap_y = H - 110 - int((asc + desc) * 1.26 * n)
        draw_multiline(d, (MARGIN, cap_y), bl, body, hx(pal["text_sec"]), leading=1.26)
    return img

def render_cta(spec, pal):
    img, d = base_canvas(pal)
    fs = fonts()
    # silhueta de torres ao fundo (fechamento)
    layer = Image.new("RGB", (W, H), hx(pal["bg"]))
    ld = ImageDraw.Draw(layer)
    motif_grid_building(ld, pal, W // 2, H // 2 + 40)
    img = Image.blend(img, layer, 0.20)
    d = ImageDraw.Draw(img)
    chrome(d, pal, spec.get("plan"), spec["idx"], spec["total"], spec.get("layer"))
    y = 280
    head = fs["head"](82)
    lines = wrap_to_width(d, spec["headline"], head, W - 2 * MARGIN)
    y = draw_multiline(d, (MARGIN, y), lines, head, hx(pal["text"]),
                       leading=1.0, highlight=spec.get("hl"),
                       hi_fill=hx(pal["accent"])) + 50
    # botão desenhado no slide
    label = spec.get("button", "FALAR COM UM ESPECIALISTA")
    bf = fs["tag"](34)
    tw = d.textlength(label, font=bf)
    pad = 40; bh = 84
    bx1 = MARGIN; bx2 = bx1 + tw + pad * 2
    if bx2 > W - MARGIN: bx2 = W - MARGIN
    d.rounded_rectangle([bx1, y, bx2, y + bh], radius=14, fill=hx(pal["accent"]))
    d.text((bx1 + pad, y + 22), label, font=bf, fill=hx(pal["bg"]))
    # microcopy abaixo
    d.text((MARGIN, y + bh + 26), "Link na bio · construcaoconectada.com.br",
           font=fs["body"](30), fill=hx(pal["text_sec"]))
    return img

RENDERERS = {
    "cover": render_cover, "body": render_body,
    "mockup": render_mockup, "cta": render_cta,
    "founder": render_founder,
}

def main():
    spec_path, out_dir = sys.argv[1], sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    spec = json.load(open(spec_path, encoding="utf-8"))
    # REGRA: cada carrossel de PRODUTO deve ter >=1 screenshot real (shot).
    # Carrosséis de opinião (que contêm slides 'founder', ex.: Ideia-News) são dispensados.
    for ci, carr in enumerate(spec["carrosseis"], 1):
        is_opinion = any(sl.get("role") == "founder" for sl in carr["slides"])
        if not is_opinion and not any(sl.get("shot") for sl in carr["slides"]):
            raise SystemExit(
                f"ERRO: carrossel {ci} (de produto) não tem nenhum slide com 'shot' "
                f"(screenshot real da CC). Cada carrossel de produto precisa de pelo menos "
                f"1 mockup real da solução.")
        for sl in carr["slides"]:
            if sl.get("shot"):
                p = os.path.join(SHOTS_DIR, sl["shot"])
                if not os.path.exists(p):
                    raise SystemExit(f"ERRO: screenshot não encontrado: {p}")
    made = []
    # Checklist B2B ponto 13: escaneabilidade — avisa (não bloqueia) slides muito longos
    def _wc(s): return len((s or "").split())
    for ci, carr in enumerate(spec["carrosseis"], 1):
        for si, sl in enumerate(carr["slides"], 1):
            hw = _wc(sl.get("headline"))
            if hw > 14:
                print(f"[escaneabilidade] C{ci} S{si}: headline com {hw} palavras (ideal ≤12).")
            if _wc(sl.get("body")) > 34:
                print(f"[escaneabilidade] C{ci} S{si}: body longo (ideal ≤30 palavras).")
    for ci, carr in enumerate(spec["carrosseis"], 1):
        pal = PALETTES[carr["palette"]]
        total = len(carr["slides"])
        for si, sl in enumerate(carr["slides"], 1):
            sl["idx"], sl["total"] = si, total
            sl.setdefault("plan", carr.get("plan"))
            sl.setdefault("layer", carr.get("layer"))
            r = RENDERERS.get(sl["role"], render_body)
            img = r(sl, pal)
            fn = f"carrossel{ci}_slide{si}.png"
            fp = os.path.join(out_dir, fn)
            img.save(fp, "PNG")
            made.append(fp)
            print("rendered", fn)
    print("TOTAL", len(made))

if __name__ == "__main__":
    main()
