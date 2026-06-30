#!/usr/bin/env python3
"""
Exemplo de uso ponta a ponta da skill cc-collab-carrossel.

Fluxo:
1. Preencher DadosReportagem com fatos extraidos da materia (WebFetch na materia real).
2. Gerar o rascunho de copy com o framework narrativo.
3. MOSTRAR O RASCUNHO AO USUARIO E AGUARDAR APROVACAO EXPLICITA antes de renderizar
   (ver references/aprovacao.md — isso e regra fixa desta conta, nao e opcional).
4. So depois de aprovado: escolher imagens de fundo reais (BackgroundLibrary) e
   renderizar os PNGs finais (CarrosselBuilder).

Rode como referencia/template — adapte os dados a cada reportagem nova.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from copywriting_framework import DadosReportagem, montar_copy_slides, montar_legenda, CHECKLIST_QUALIDADE
from background_library import BackgroundLibrary
from render_engine import CarrosselBuilder, DEFAULT_BACKGROUNDS_DIR


def gerar_rascunho(dados: DadosReportagem, acao_observada: str):
    slides = montar_copy_slides(dados, acao_observada)
    legenda = montar_legenda(dados, acao_observada)
    print("=" * 80)
    print(f"RASCUNHO DE COPY — {dados.empresa} × Construção Conectada")
    print("=" * 80)
    for n, s in slides.items():
        print(f"\n--- Slide {n} ({s['tipo']}) ---")
        for k, v in s.items():
            if k != "tipo":
                print(f"{k}: {v}")
    print("\n--- Legenda ---")
    print(legenda)
    print("\n--- Checklist de qualidade (revisar antes de aprovar) ---")
    for item in CHECKLIST_QUALIDADE:
        print(f"[ ] {item}")
    print("\n" + "=" * 80)
    return slides, legenda


def aprovar_com_usuario():
    resposta = input("\nAprova este rascunho para renderizacao? (sim/nao/editar): ").strip().lower()
    return resposta == "sim"


def renderizar(slides: dict, out_dir: str, backgrounds_dir=None, logo_path=None):
    lib = BackgroundLibrary(backgrounds_dir or DEFAULT_BACKGROUNDS_DIR)
    builder = CarrosselBuilder(out_dir=out_dir, logo_path=logo_path, backgrounds_dir=backgrounds_dir)
    usados = []

    for n in sorted(slides):
        s = slides[n]
        total = len(slides)
        num = f"{n:02d}/{total:02d}"
        if s["tipo"] == "capa":
            builder.add_slide_capa(s["headline"], s["subheadline"], s["fonte"], num=num)
        elif s["tipo"] == "texto":
            builder.add_slide_texto(s["kicker"], s["headline"], s["apoio"], s["fonte"], num=num)
        elif s["tipo"] == "visual":
            caminho = lib.escolher(s.get("imagem_keywords", []), excluir=usados)
            if caminho is None:
                raise FileNotFoundError(
                    f"Slide {n} pede imagem real (keywords={s.get('imagem_keywords')}) mas a pasta "
                    f"de fundos esta vazia. Coloque screenshots/fotos em {backgrounds_dir or DEFAULT_BACKGROUNDS_DIR} "
                    f"antes de renderizar — nunca usar placeholder de texto no lugar de imagem."
                )
            usados.append(caminho)
            builder.add_slide_visual(caminho, s["kicker"], s["headline"], s["legenda"], num=num)
        elif s["tipo"] == "metricas":
            builder.add_slide_metricas(s["kicker"], s["metricas"], s["conclusao"], s["fonte"], num=num)
        elif s["tipo"] == "convite":
            builder.add_slide_convite(s["headline"], s["apoio"], s["rodape"], num=num, icone=s.get("icone", "partnership"))
        elif s["tipo"] == "cta":
            builder.add_slide_cta(s["headline"], s["botao_texto"], s["site"], num=num)

    return builder.render_all()


if __name__ == "__main__":
    dados = DadosReportagem(
        empresa="Moura Dubeux",
        ceo_nome="Diego Villar",
        ceo_cargo="CEO",
        citacao="Diego Villar, CEO da Moura Dubeux, esta passando mais tempo nas obras.",
        fonte_nome="Metro Quadrado",
        fonte_ano="2026",
        contexto_dor="Lideranca que escolhe estar perto da operacao para garantir excelencia.",
    )
    slides, legenda = gerar_rascunho(dados, acao_observada="passando mais tempo nas obras")

    if aprovar_com_usuario():
        paths = renderizar(
            slides,
            out_dir="./_out_exemplo",
            backgrounds_dir="/Users/valente/Documents/cc-marketing/assets_reais",
        )
        print(f"\n{len(paths)} slides renderizados em ./_out_exemplo")
    else:
        print("\nRascunho nao aprovado. Edite copywriting_framework.py / os dados e rode novamente.")
