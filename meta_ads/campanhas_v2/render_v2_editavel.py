#!/usr/bin/env python3
"""
Campanhas Meta v2 — EDITÁVEIS no Canva.

Reusa o motor comprovado meta_ads/campanhas/carrossel_engine.py (import via HTML
com data-document-role=page → texto editável no Canva, dentro da zona segura 980px).
Só troca a COPY para a v2 aprovada; mantém as keywords de fundo já comprovadas do v1.

Saídas:
  PNG:  meta_ads/campanhas_v2/out_editavel/<slug>/slide_XX.png
  HTML: meta_ads/campanhas_v2/export_editavel/<slug>.html  (importar este no Canva)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "campanhas"))
from carrossel_engine import ROOT, render_lote  # noqa: E402

OUT_PNG = Path(__file__).resolve().parent / "out_editavel"
OUT_EXPORT = Path(__file__).resolve().parent / "export_editavel"

CTA = ("cta", None, None,
       'Fale com nossa equipe <span class="hl">no bot&atilde;o abaixo</span>.',
       "Falar no WhatsApp")

CAMPANHAS = [
    {
        "n": 1, "slug": "c1_gestao_turnkey", "nome": "CC v2 - Gestao Turnkey",
        "slides": [
            ("capa", ["fachada", "edificio", "construcao", "escala", "predios"],
             "PARA QUEM QUER EXPANDIR",
             'Expanda as opera&ccedil;&otilde;es sem virar <span class="hl">ref&eacute;m do canteiro</span>.',
             "Sua empresa j&aacute; est&aacute; pronta para o pr&oacute;ximo passo."),
            ("corpo", ["gestao", "reuniao", "sala controle", "controle", "dashboard"],
             "O SEU TEMPO",
             'Seu <span class="hl">tempo</span> &eacute; caro demais para apagar imprevistos, compras e gest&atilde;o de equipe.',
             "Ele &eacute; o seu ativo mais estrat&eacute;gico."),
            ("corpo", ["cronograma", "planejamento", "4d", "metricas", "gantt"],
             "O QUE VOC&Ecirc; GANHA",
             'Controle total, custo <span class="hl">previs&iacute;vel ao mil&iacute;metro</span> e prazo cumprido.',
             "Sem abrir m&atilde;o da sua rotina estrat&eacute;gica nem da sua paz."),
            ("corpo", ["equipe", "engenheiros", "parceria", "obra", "reuniao"],
             "COMO FUNCIONA &middot; GEST&Atilde;O TURNKEY REGIONAL",
             'Cuidamos de tudo, da <span class="hl">viabilidade t&eacute;cnica &agrave; entrega das chaves</span>.',
             "Voc&ecirc; lidera o mercado; n&oacute;s conduzimos a engenharia."),
            CTA,
        ],
    },
    {
        "n": 2, "slug": "c2_bim_canteiro", "nome": "CC v2 - BIM no Canteiro",
        "slides": [
            ("capa", ["bim", "canteiro", "realidade aumentada", "capacete", "ar"],
             "CONSTRUTORAS COM BIM",
             'Tire o BIM da tela e ponha o modelo <span class="hl">para trabalhar</span> no canteiro.',
             "Eleve o n&iacute;vel da sua obra."),
            ("corpo", ["bim", "modelo", "3d", "holografico", "tablet"],
             "ONDE O DINHEIRO &Eacute; GASTO",
             'Seu retorno tem que aparecer <span class="hl">onde o dinheiro &eacute; gasto</span>: na execu&ccedil;&atilde;o.',
             "Voc&ecirc; j&aacute; investiu em modelagem 3D de alta qualidade."),
            ("corpo", ["compatibilizacao", "mep", "tubulacoes", "canteiro", "trabalhadores"],
             "CONSTRUIR CONECTADO",
             'A informa&ccedil;&atilde;o flui do projetista ao mestre, <span class="hl">sem retrabalho</span> e sem d&uacute;vida de projeto 2D.',
             "Sem barreiras entre escrit&oacute;rio e canteiro."),
            ("corpo", ["bim", "wireframe", "estrutura", "pilar", "dados"],
             "A METODOLOGIA &middot; CONSTRU&Ccedil;&Atilde;O CONECTADA",
             'Modelos est&aacute;ticos viram <span class="hl">ferramenta de produ&ccedil;&atilde;o di&aacute;ria</span>.',
             "O planejado passa a ser o executado."),
            CTA,
        ],
    },
    {
        "n": 3, "slug": "c3_workshop_incompany", "nome": "CC v2 - Workshop In-Company",
        "slides": [
            ("capa", ["reuniao", "escritorio", "engenheiros", "pranchas", "projeto"],
             "DIRETORES E CEOs",
             'Sua empresa sabe que precisa inovar. Falta o <span class="hl">caminho por onde come&ccedil;ar</span>.',
             "Diagn&oacute;stico e inova&ccedil;&atilde;o para a sua lideran&ccedil;a."),
            ("corpo", ["digital", "rede", "conectada", "integracao", "smart"],
             "TRANSFORMA&Ccedil;&Atilde;O REAL",
             'Vantagem competitiva exige integrar <span class="hl">IA, BIM e tecnologia</span> ao seu neg&oacute;cio.',
             "Aplicadas &agrave; realidade e &agrave; cultura da sua empresa."),
            ("corpo", ["reuniao", "equipe", "parceria", "escritorio"],
             "SEM TENTATIVA E ERRO",
             'Sua lideran&ccedil;a merece um <span class="hl">roteiro seguro</span>, n&atilde;o solu&ccedil;&otilde;es soltas.',
             "Que conecte processos, pessoas e tecnologia de forma lucrativa."),
            ("corpo", ["capacete", "realidade aumentada", "engenharia", "pranchas"],
             "A SOLU&Ccedil;&Atilde;O &middot; WORKSHOP PRESENCIAL IN-COMPANY",
             '2 dias de imers&atilde;o e um <span class="hl">Plano de Inova&ccedil;&atilde;o exclusivo</span>.',
             "Levamos nossa intelig&ecirc;ncia para dentro da sua estrutura."),
            CTA,
        ],
    },
    {
        "n": 4, "slug": "c4_incorporadoras", "nome": "CC v2 - Incorporadoras",
        "slides": [
            ("capa", ["fachada", "edificio", "predios", "cidade", "escala"],
             "M&Uacute;LTIPLOS EMPREENDIMENTOS",
             'Controle cada empreendimento em tempo real e <span class="hl">antecipe o problema</span>.',
             "Antes que ele custe caro."),
            ("corpo", ["dashboard", "plataforma", "software", "tela", "produto"],
             "A JANELA DE CORRE&Ccedil;&Atilde;O",
             'Relat&oacute;rio manual atrasado &eacute; <span class="hl">janela perdida</span> para corrigir desvio financeiro.',
             "Gerir alta escala exige dado do campo em tempo real."),
            ("corpo", ["sala controle", "gestao", "metricas", "4d", "cronograma"],
             "MARGENS BLINDADAS",
             'A diretoria enxerga o <span class="hl">status real de cada canteiro</span> e blinda a margem.',
             "M&aacute;xima previsibilidade f&iacute;sica e seguran&ccedil;a de caixa."),
            ("corpo", ["cidade", "conectada", "rede", "multiplos", "canteiros"],
             "O ECOSSISTEMA &middot; CONSTRU&Ccedil;&Atilde;O CONECTADA",
             'Dados de campo centralizados e <span class="hl">controle rigoroso de avan&ccedil;o f&iacute;sico</span>.',
             "Governan&ccedil;a &aacute;gil, espec&iacute;fica para incorporadoras."),
            CTA,
        ],
    },
    {
        "n": 5, "slug": "c5_infra_energia", "nome": "CC v2 - Infraestrutura e Energia",
        "slides": [
            ("capa", ["industria", "planta industrial", "obras industriais", "escala"],
             "OBRAS PESADAS",
             'Em infraestrutura e energia, informa&ccedil;&atilde;o r&aacute;pida <span class="hl">economiza milh&otilde;es</span>.',
             "M&aacute;xima efici&ecirc;ncia na gest&atilde;o de ativos complexos."),
            ("corpo", ["canteiro", "monitoramento", "sensor", "iot", "controle"],
             "DADOS EM M&Atilde;OS",
             'Dado &aacute;gil otimiza <span class="hl">frota, insumo pesado e caminho cr&iacute;tico</span>, todo dia.',
             "Obras de infra operam com margem e prazo no limite."),
            ("corpo", ["dados", "digitalizacao", "canteiro", "estrutura", "fundacao"],
             "DESPERD&Iacute;CIO VIRA LUCRO",
             'O dado de campo alimenta a engenharia na hora e <span class="hl">desperd&iacute;cio vira lucro</span>.',
             "Efici&ecirc;ncia nasce da resposta em tempo real."),
            ("corpo", ["industria", "instalacoes", "mep", "monitoramento"],
             "A METODOLOGIA &middot; CONSTRU&Ccedil;&Atilde;O CONECTADA",
             'Controle dos ativos por <span class="hl">modelos BIM ativos e intelig&ecirc;ncia de dados</span> em campo.',
             "Aplicada &agrave; Infraestrutura e Energia."),
            CTA,
        ],
    },
    {
        "n": 6, "slug": "c6_governanca_financeiro", "nome": "CC v2 - Governanca e Mercado Financeiro",
        "slides": [
            ("capa", ["cidade", "predios", "escala", "fachada", "edificio"],
             "FUNDOS E INVESTIDORES",
             'Governan&ccedil;a impec&aacute;vel e risco controlado, <span class="hl">direto do canteiro</span>.',
             "Eleve a confian&ccedil;a de fundos e investidores."),
            ("corpo", ["dashboard", "plataforma", "metricas", "tela", "software"],
             "O QUE O MERCADO VALORIZA",
             'O maior valor de um ativo &eacute; a <span class="hl">previsibilidade e a precis&atilde;o</span> da informa&ccedil;&atilde;o.',
             "Para comit&ecirc;s de governan&ccedil;a e o mercado financeiro."),
            ("corpo", ["sala controle", "gestao", "metricas", "4d"],
             "RISCO MITIGADO",
             'Dado t&eacute;cnico vira <span class="hl">m&eacute;trica clara de mitiga&ccedil;&atilde;o de risco</span> e transpar&ecirc;ncia.',
             "Acelerando a capta&ccedil;&atilde;o de novos aportes."),
            ("corpo", ["dados", "digitalizacao", "bim", "estrutura", "monitoramento"],
             "A PLATAFORMA &middot; CONSTRU&Ccedil;&Atilde;O CONECTADA",
             'Dados de obra <span class="hl">audit&aacute;veis, rastre&aacute;veis e integrados</span> em tempo real.',
             "Ferramenta essencial de Governan&ccedil;a Corporativa."),
            CTA,
        ],
    },
]

if __name__ == "__main__":
    render_lote(CAMPANHAS, OUT_PNG, OUT_EXPORT, com_pdf=False)
    print("\nOK: 6 campanhas v2 EDITAVEIS (PNG + HTML import Canva).")
