#!/usr/bin/env python3
"""
Gerador dos carrosseis de anuncio Meta (Instagram) da Construcao Conectada — v2.

Estilo ANUNCIO: fundo fotografico full-bleed + overlay grafite-azul + titulo
pesado (Barlow Condensed) com acento dourado cirurgico + CTA com botao simulado.

Paleta travada da conta: branco/grafite + azul #0080ff + dourado #c9a227.
Nunca vermelho/laranja/verde-neon. Nunca emoji. Logo CC discreto a partir do slide 2.
Tom parceiro, nunca vendedor.

Uso:
    python3 build_campanhas.py 1        # renderiza so a campanha 1 (piloto)
    python3 build_campanhas.py all      # renderiza as 6
"""
import base64
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent.parent
SKILL = PROJECT / ".claude" / "skills" / "cc-collab-carrossel" / "assets"
FONTS = SKILL / "fonts"
LOGO = SKILL / "brand" / "cc_logo.png"
BGDIR = PROJECT / "assets" / "imagens-fundo"
OUT = HERE / "out"


def b64(path):
    return base64.b64encode(Path(path).read_bytes()).decode()


LOGO_B64 = b64(LOGO)


def css():
    return f"""
@font-face {{ font-family:'Barlow'; src:url('file://{FONTS}/BarlowCondensed-SemiBold.ttf'); font-weight:700; }}
@font-face {{ font-family:'Barlow'; src:url('file://{FONTS}/BarlowCondensed-Regular.ttf'); font-weight:400; }}
@font-face {{ font-family:'Barlow'; src:url('file://{FONTS}/BarlowCondensed-Light.ttf'); font-weight:300; }}
@font-face {{ font-family:'Mono'; src:url('file://{FONTS}/JetBrainsMono-Variable.ttf'); }}
:root{{ --blue:#0080ff; --blue-dark:#0050cc; --gold:#c9a227; --ink:#0a1220; }}
*{{margin:0;padding:0;box-sizing:border-box;}}
body{{width:1080px;height:1080px;font-family:'Barlow',sans-serif;overflow:hidden;}}
.frame{{width:1080px;height:1080px;position:relative;overflow:hidden;background:var(--ink);}}
.bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;
   filter:saturate(.55) brightness(.9) contrast(1.03);}}
.cool{{position:absolute;inset:0;background:#0a3a80;mix-blend-mode:color;opacity:.24;}}
.veil{{position:absolute;inset:0;background:
   linear-gradient(178deg, rgba(10,18,32,.60) 0%, rgba(10,18,32,.30) 34%, rgba(7,12,24,.74) 72%, rgba(6,10,20,.96) 100%);}}
.badge{{position:absolute;top:52px;left:56px;display:flex;align-items:center;gap:14px;z-index:6;}}
.badge img{{width:34px;height:34px;filter:brightness(0) invert(1);}}
.badge span{{font-weight:700;font-size:19px;letter-spacing:2px;color:#fff;}}
.tag{{position:absolute;top:56px;right:56px;font-family:'Mono';font-size:15px;letter-spacing:3px;
   color:rgba(255,255,255,.72);text-transform:uppercase;z-index:6;}}
.content{{position:absolute;left:56px;right:56px;bottom:112px;z-index:5;}}
.rule{{width:60px;height:5px;background:var(--gold);margin-bottom:26px;}}
.kicker{{font-family:'Mono';font-size:19px;letter-spacing:3px;color:#7fbfff;text-transform:uppercase;margin-bottom:18px;}}
.hook{{font-weight:700;font-size:82px;line-height:.99;color:#fff;letter-spacing:-.5px;max-width:940px;}}
.title{{font-weight:700;font-size:52px;line-height:1.06;color:#fff;letter-spacing:-.2px;max-width:900px;}}
.g{{color:var(--gold);}}
.foot{{position:absolute;left:56px;right:56px;bottom:48px;display:flex;justify-content:space-between;
   align-items:center;z-index:6;color:rgba(255,255,255,.62);font-family:'Mono';font-size:15px;letter-spacing:2px;}}
.swipe{{display:flex;align-items:center;gap:9px;color:rgba(255,255,255,.85);}}
.track{{position:absolute;left:0;right:0;bottom:0;height:6px;background:rgba(255,255,255,.14);z-index:6;}}
.track .fill{{height:100%;background:var(--gold);}}
.pix{{position:absolute;top:150px;left:56px;z-index:4;}}
/* CTA */
.cta{{position:absolute;inset:0;background:linear-gradient(140deg,#0a3ea0 0%,#0080ff 100%);}}
.content.mid{{bottom:auto;top:50%;transform:translateY(-50%);}}
.btn{{display:inline-flex;align-items:center;gap:16px;background:#fff;border-radius:14px;
   padding:24px 34px;margin-top:34px;box-shadow:0 20px 60px rgba(0,20,60,.35);}}
.btn span{{font-weight:700;font-size:27px;color:var(--blue-dark);letter-spacing:.3px;}}
"""


ARROW = ('<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
         'stroke-width="2.2"><path d="M4 12h15"/><path d="M13 6l6 6-6 6"/></svg>')
WA = ('<svg width="30" height="30" viewBox="0 0 24 24" fill="#0050cc"><path d="M12 2a10 10 0 0 0-8.6 15l-1.3 4.7 4.8-1.3A10 10 0 1 0 12 2zm0 2a8 8 0 1 1-4.1 14.9l-.3-.2-2.8.7.8-2.7-.2-.3A8 8 0 0 1 12 4zm-3 4.2c-.2 0-.5 0-.7.4-.2.4-.9 1-.9 2.3s1 2.6 1.1 2.8c.1.2 1.9 3 4.7 4.1 2.3.9 2.8.7 3.3.7.5-.1 1.6-.7 1.9-1.3.2-.6.2-1.2.2-1.3-.1-.1-.3-.2-.6-.3l-2-1c-.3-.1-.5-.1-.7.1l-.7.9c-.1.2-.3.2-.5.1-.7-.3-1.4-.6-2.2-1.5-.6-.7-1-1.5-1.1-1.7-.1-.2 0-.4.1-.5l.5-.6c.1-.2.1-.3.2-.5 0-.2 0-.3 0-.5l-.9-2c-.2-.5-.4-.4-.6-.4z"/></svg>')

def track(total, idx):
    pct = round((idx + 1) / total * 100)
    return f'<div class="track"><div class="fill" style="width:{pct}%;"></div></div>'


def pixel_svg():
    import random
    random.seed(3)
    rects = ""
    for row in range(4):
        for col in range(11):
            if random.random() < 0.10 + col * 0.065:
                x, y = col * 26, row * 26
                s = 11 if random.random() > 0.4 else 6
                c = "#ffffff" if random.random() > 0.32 else "#c9a227"
                o = round(random.uniform(.35, .9), 2)
                rects += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{c}" opacity="{o}"/>'
    return f'<svg class="pix" width="300" height="120" viewBox="0 0 300 110">{rects}</svg>'


BRAND = "CONSTRUÇÃO CONECTADA"
SITE = "construcaoconectada.com.br"


def slide_hook(bg, kicker, hook_html, tag, num, total):
    return f"""
<div class="frame">
  <img class="bg" src="data:image/png;base64,{b64(bg)}"/>
  <div class="cool"></div>
  <div class="veil"></div>
  <div class="tag">{tag}</div>
  <div class="content">
    <div class="rule"></div>
    <div class="kicker">{kicker}</div>
    <div class="hook">{hook_html}</div>
  </div>
  {track(total,0)}
  <div class="foot"><span>{num}</span><span class="swipe">arraste {ARROW}</span></div>
</div>"""


def slide_body(bg, kicker, title_html, num, total, idx):
    return f"""
<div class="frame">
  <img class="bg" src="data:image/png;base64,{b64(bg)}"/>
  <div class="cool"></div>
  <div class="veil"></div>
  <div class="badge"><img src="data:image/png;base64,{LOGO_B64}"/><span>{BRAND}</span></div>
  <div class="content">
    <div class="rule"></div>
    <div class="kicker">{kicker}</div>
    <div class="title">{title_html}</div>
  </div>
  {track(total,idx)}
  <div class="foot"><span>{num}</span><span class="swipe">arraste {ARROW}</span></div>
</div>"""


def slide_cta(title_html, btn_text, num, total):
    return f"""
<div class="frame">
  <div class="cta"></div>
  {pixel_svg()}
  <div class="badge"><img src="data:image/png;base64,{LOGO_B64}"/><span>{BRAND}</span></div>
  <div class="content mid">
    <div class="rule" style="background:#fff;"></div>
    <div class="title">{title_html}</div>
    <div class="btn">{WA}<span>{btn_text}</span></div>
  </div>
  {track(total,total-1)}
  <div class="foot"><span>{SITE}</span><span>{num}</span></div>
</div>"""


# ---------------------------------------------------------------------------
# Conteudo das 6 campanhas (copy v2 aprovada)
# ---------------------------------------------------------------------------
CAMPANHAS = {
    1: {
        "nome": "gestao_turnkey",
        "tag": "GESTÃO TURNKEY",
        "slides": [
            ("hook", "a3tpog", "PARA QUEM QUER EXPANDIR",
             'Expanda as operações sem virar <span class="g">refém do canteiro</span>.'),
            ("body", "ytj3pz", "O SEU TEMPO",
             'Sua empresa está pronta para o próximo passo. Seu <span class="g">tempo</span>, não — ele é caro demais para apagar imprevistos, tocar compras e gerenciar equipe.'),
            ("body", "qfhudp", "O QUE VOCÊ GANHA",
             'Controle total, custo previsível <span class="g">ao milímetro</span> e prazo cumprido — sem abrir mão da sua rotina estratégica.'),
            ("body", "8uiouk", "COMO FUNCIONA",
             'Na <span class="g">Gestão Turnkey Regional</span>, cuidamos de tudo: da viabilidade técnica à entrega das chaves. Você lidera o mercado; nós conduzimos a engenharia.'),
            ("cta", None, None, 'Fale com nossa equipe <span class="g">no botão abaixo</span>.'),
        ],
    },
    2: {
        "nome": "bim_canteiro",
        "tag": "BIM NO CANTEIRO",
        "slides": [
            ("hook", "92tepx", "CONSTRUTORAS COM BIM",
             'Tire o BIM da tela e ponha o modelo <span class="g">para trabalhar</span> no canteiro.'),
            ("body", "vzm7ev", "SEU INVESTIMENTO",
             'Se você já investiu em modelagem 3D de alta qualidade, o retorno tem que aparecer onde o dinheiro é <span class="g">realmente gasto</span>: na execução.'),
            ("body", "dgrgj9", "CONSTRUIR CONECTADO",
             'Informação fluindo sem barreira, do projetista ao mestre — <span class="g">sem retrabalho</span>, sem dúvida de interpretação de projeto 2D.'),
            ("body", "imnb0q", "A METODOLOGIA",
             'A <span class="g">Construção Conectada</span> transforma modelos estáticos em ferramenta de produção diária. O planejado passa a ser o executado.'),
            ("cta", None, None, 'Fale com nossa equipe <span class="g">no botão abaixo</span>.'),
        ],
    },
    3: {
        "nome": "workshop_incompany",
        "tag": "WORKSHOP IN-COMPANY",
        "slides": [
            ("hook", "h3385", "DIRETORES E CEOs",
             'Sua empresa sabe que precisa inovar. Falta o <span class="g">caminho</span> por onde começar.'),
            ("body", "a3tpog", "TRANSFORMAÇÃO REAL",
             'Vantagem competitiva exige integrar <span class="g">Inteligência Artificial, BIM</span> e tecnologia à realidade e à cultura do seu negócio.'),
            ("body", "ytj3pz", "SEM TENTATIVA E ERRO",
             'Em vez de testar soluções soltas, sua liderança merece um <span class="g">roteiro seguro</span> que conecte processos, pessoas e tecnologia.'),
            ("body", "vzm7ev", "O QUE OFERECEMOS",
             'Um <span class="g">Workshop Presencial In-Company</span>: 2 dias de imersão, diagnóstico profundo e um Plano de Inovação exclusivo.'),
            ("cta", None, None, 'Fale com nossa equipe <span class="g">no botão abaixo</span>.'),
        ],
    },
    4: {
        "nome": "incorporadoras",
        "tag": "INCORPORADORAS",
        "slides": [
            ("hook", "ytj3pz", "MÚLTIPLOS EMPREENDIMENTOS",
             'Controle cada empreendimento em tempo real e <span class="g">antecipe</span> o problema antes que ele custe.'),
            ("body", "a3tpog", "ALTA ESCALA",
             'Gerir ativos de alta escala exige dado do campo em tempo real. Relatório manual atrasado é <span class="g">janela perdida</span> para corrigir desvio financeiro.'),
            ("body", "qfhudp", "SUA MARGEM PROTEGIDA",
             'Previsibilidade física e segurança de caixa vêm quando a diretoria enxerga o <span class="g">status real</span> de cada canteiro.'),
            ("body", "8uiouk", "O ECOSSISTEMA",
             'A <span class="g">Construção Conectada</span> para incorporadoras: dados de campo centralizados, controle de avanço físico e governança ágil.'),
            ("cta", None, None, 'Fale com nossa equipe <span class="g">no botão abaixo</span>.'),
        ],
    },
    5: {
        "nome": "infra_energia",
        "tag": "INFRAESTRUTURA E ENERGIA",
        "slides": [
            ("hook", "kdfuq4", "OBRAS PESADAS",
             'Em infraestrutura e energia, informação rápida <span class="g">economiza milhões</span>.'),
            ("body", "aorgyo", "MARGEM E PRAZO",
             'Obras de infra operam no limite. Dado ágil otimiza frota, insumo pesado e <span class="g">caminho crítico</span> do cronograma — todo dia.'),
            ("body", "bevei9", "TEMPO REAL",
             'Eficiência em ativo complexo nasce da resposta imediata. Quando o dado de campo alimenta a engenharia na hora, <span class="g">desperdício vira lucro</span>.'),
            ("body", "s1n3xx", "A METODOLOGIA",
             'A <span class="g">Construção Conectada</span> aplicada à infra consolida o controle dos ativos por modelos BIM ativos e inteligência de dados em campo.'),
            ("cta", None, None, 'Fale com nossa equipe <span class="g">no botão abaixo</span>.'),
        ],
    },
    6: {
        "nome": "governanca_financeiro",
        "tag": "GOVERNANÇA E MERCADO FINANCEIRO",
        "slides": [
            ("hook", "a3tpog", "FUNDOS E INVESTIDORES",
             'Governança impecável e risco controlado — <span class="g">direto do canteiro</span>.'),
            ("body", "qfhudp", "O QUE O MERCADO VALORIZA",
             'Para comitês de governança, o maior valor de um ativo é a <span class="g">previsibilidade</span> e a precisão da informação.'),
            ("body", "ytj3pz", "RISCO E TRANSPARÊNCIA",
             'Transformamos dado técnico de engenharia em métrica clara de <span class="g">mitigação de risco</span> — acelerando a captação de aportes.'),
            ("body", "vzm7ev", "A PLATAFORMA",
             'A <span class="g">Construção Conectada</span> é ferramenta de Governança Corporativa: dados de obra auditáveis, rastreáveis e integrados em tempo real.'),
            ("cta", None, None, 'Fale com nossa equipe <span class="g">no botão abaixo</span>.'),
        ],
    },
}


# resolve prefixo curto -> arquivo real de fundo
def resolve_bg(prefix):
    for f in BGDIR.glob("*.png"):
        if prefix in f.name:
            return f
    raise FileNotFoundError(f"Fundo com prefixo '{prefix}' nao encontrado em {BGDIR}")


def build_campaign(cid, page):
    camp = CAMPANHAS[cid]
    total = len(camp["slides"])
    outdir = OUT / f"c{cid}_{camp['nome']}"
    outdir.mkdir(parents=True, exist_ok=True)
    paths = []
    for i, sl in enumerate(camp["slides"], 1):
        kind = sl[0]
        num = f"{i:02d}/{total:02d}"
        if kind == "hook":
            _, bg, kicker, hook = sl
            body = slide_hook(resolve_bg(bg), kicker, hook, camp["tag"], num, total)
        elif kind == "body":
            _, bg, kicker, title = sl
            body = slide_body(resolve_bg(bg), kicker, title, num, total, i - 1)
        else:  # cta
            body = slide_cta(sl[3], "FALAR NO WHATSAPP", num, total)
        html = f"<html><head><meta charset='utf-8'><style>{css()}</style></head><body>{body}</body></html>"
        hp = outdir / f"slide_{i:02d}.html"
        hp.write_text(html, encoding="utf-8")
        page.goto(f"file://{hp}")
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(200)
        pp = outdir / f"c{cid}_slide_{i:02d}.png"
        page.screenshot(path=str(pp))
        paths.append(pp)
        print(f"  c{cid} slide {i}/{total} [{kind}] -> {pp.name}")
    return paths


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else "1"
    ids = list(CAMPANHAS) if arg == "all" else [int(arg)]
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1080, "height": 1080})
        for cid in ids:
            print(f"Campanha {cid} — {CAMPANHAS[cid]['nome']}")
            build_campaign(cid, page)
        browser.close()
    print("OK")


if __name__ == "__main__":
    main()
