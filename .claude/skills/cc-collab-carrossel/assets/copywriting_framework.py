#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Framework de copy para carrossel B2B "Reportagem -> Collab".

Codifica o arco narrativo de 7 passos (gancho -> dor -> gargalo -> reconhecimento
-> solução natural -> expansão/parceria -> CTA) para transformar uma reportagem real
sobre um CEO/empresa do setor em um carrossel que:
  - usa a empresa citada como gancho de autoridade (gera atenção do mercado);
  - valida a dor dela sem apontar falha (reconhece o mérito do que já faz);
  - mostra a evolução técnica natural (BIM -> Planejamento 4D) como vitrine, não venda;
  - abre o funil para QUALQUER empresa do setor a partir do slide de expansão;
  - fecha com 2 CTAs: convite à empresa citada (collab) + convite ao mercado (lead).

Regras de tom fixas (não negociáveis nesta conta):
  - nunca emoji
  - nunca vermelho
  - nunca tom provocativo / apontando falha
  - sempre parceiro, nunca vendedor
"""
from dataclasses import dataclass, field


@dataclass
class DadosReportagem:
    empresa: str
    ceo_nome: str
    ceo_cargo: str = "CEO"
    citacao: str = ""              # frase real entre aspas, extraída da matéria
    fonte_nome: str = ""           # ex: "Metro Quadrado"
    fonte_ano: str = ""
    contexto_dor: str = ""         # 1-2 frases sobre o desafio de mercado citado na matéria
    metricas: list = field(default_factory=list)  # [{"valor":"48h","label":"...","cor":"blue"}]


ARCO_NARRATIVO = [
    ("gancho", "Por que a decisão de {ceo_nome} de {acao_observada} é relevante para o mercado agora?"),
    ("dor", "Citação real de {ceo_nome} + contexto setorial. Reconhecer a dor, não explorá-la."),
    ("gargalo", "Nomear o limite físico/estrutural por trás da dor (ex: tempo de liderança não escala)."),
    ("reconhecimento", "{empresa} já domina a camada anterior da solução (ex: BIM). Isso é mérito, não deficiência."),
    ("solucao_natural", "Apresentar o próximo passo como evolução natural de quem já chegou até aqui (ex: Planejamento 4D)."),
    ("expansao", "Tirar a exclusividade: qualquer empresa do setor pode escalar isso via parceria estratégica."),
    ("cta", "Duas chamadas: (1) convite direto à empresa citada para collab/case; (2) convite ao mercado em geral."),
]


def montar_copy_slides(dados: DadosReportagem, acao_observada: str) -> dict:
    """
    Retorna um dict {slide_n: {"kicker":..., "headline":..., "apoio":..., "fonte":...}}
    seguindo o arco de 7 passos, pronto para revisão humana antes de ir ao render_engine.
    Nenhum texto aqui é definitivo — é o RASCUNHO que deve ser mostrado ao usuário para
    aprovação explícita (ver references/aprovacao.md).
    """
    fonte = f"Fonte: {dados.fonte_nome}" + (f", {dados.fonte_ano}" if dados.fonte_ano else "")

    slides = {
        1: {
            "tipo": "capa",
            "headline": f"Por que {dados.ceo_nome} está {acao_observada}?",
            "subheadline": f"O que o case da {dados.empresa} revela sobre o futuro da gestão de obras.",
            "fonte": fonte,
        },
        2: {
            "tipo": "texto",
            "kicker": "O QUE A REPORTAGEM MOSTROU",
            "headline": dados.citacao or f"{dados.ceo_nome}, {dados.ceo_cargo} da {dados.empresa}, {acao_observada}.",
            "apoio": dados.contexto_dor or "Liderança que escolhe estar perto da operação para garantir excelência.",
            "fonte": fonte,
        },
        3: {
            "tipo": "texto",
            "kicker": "O GARGALO POR TRÁS DA DECISÃO",
            "headline": "O “olho do dono” garante a margem. Mas o tempo de quem lidera não é escalável.",
            "apoio": "Como replicar esse rigor em dezenas de obras simultâneas sem triplicar a diretoria?",
            "fonte": fonte,
        },
        4: {
            "tipo": "visual",
            "kicker": "PLANEJAMENTO 4D EM OPERAÇÃO",
            "headline": "Cronograma, modelo 3D e canteiro real conectados na mesma tela.",
            "legenda": "Tela real do produto Construção Conectada",
            "imagem_keywords": ["4d", "cronograma", "planejamento", "timeline"],
        },
        5: {
            "tipo": "metricas",
            "kicker": "O QUE O PLANEJAMENTO 4D MULTIPLICA",
            "metricas": dados.metricas or [
                {"valor": "48h", "label": "para detectar um desvio de obra", "cor": "blue", "icone": "clock"},
                {"valor": "30%", "label": "menos aditivos não previstos", "cor": "gold", "icone": "trend"},
            ],
            "conclusao": "É o “olho do dono” multiplicado por dados, em cada canteiro, ao mesmo tempo.",
            "fonte": "Referência: portfólios com BIM + planejamento 4D integrado",
        },
        6: {
            "tipo": "convite",
            "headline": f"A {dados.empresa} já pratica isso. Isso não é exclusividade das gigantes do setor.",
            "apoio": "Qualquer construtora pode escalar a visão da sua diretoria através de uma parceria estratégica — não é proposta de venda, é convite para documentar esse case.",
            "rodape": f"Construção Conectada × {dados.empresa}",
            "icone": "partnership",
        },
        7: {
            "tipo": "cta",
            "headline": "Vamos conversar sobre esse case?",
            "botao_texto": "Responder este post",
            "site": "construcaoconectada.com",
        },
    }
    return slides


def montar_legenda(dados: DadosReportagem, acao_observada: str) -> str:
    """Legenda de Instagram/LinkedIn seguindo o mesmo arco, sem emoji, dupla chamada (collab + lead geral)."""
    fonte = f"{dados.fonte_nome}" + (f", {dados.fonte_ano}" if dados.fonte_ano else "")
    return f"""{dados.empresa} × Construção Conectada: quando liderança encontra dados.

O mercado da construção muda rápido e as margens ficaram mais apertadas. A {fonte} mostrou {dados.ceo_nome}, {dados.ceo_cargo} da {dados.empresa}, {acao_observada} — sinal de uma liderança que não terceiriza o controle da operação.

A pergunta que isso levanta para todo o setor: como escalar esse mesmo nível de controle quando a empresa tem dezenas de obras simultâneas?

Empresas que já dominam BIM, como a {dados.empresa}, têm o próximo passo natural a um movimento de distância: o Planejamento 4D. Ele conecta cronograma, modelo 3D e canteiro real numa única visão, antecipando desvios antes que virem custo.

Isso não é exclusividade de quem tem porte de gigante. É uma camada que qualquer construtora pode acessar via parceria estratégica.

Gostaríamos de documentar esse case ao lado da {dados.empresa} e mostrar ao mercado que essa transformação é possível, replicável e está acontecendo agora.

Quer entender como isso funcionaria na sua construtora? O link está na bio."""


# ---------------------------------------------------------------------------
# Checklist de qualidade — rodar mentalmente (ou via lint) antes de aprovar
# ---------------------------------------------------------------------------
CHECKLIST_QUALIDADE = [
    "Nenhum slide usa emoji.",
    "Nenhuma cor vermelha aparece em destaque/alerta.",
    "O slide 2 reconhece mérito, nunca aponta falha da empresa citada.",
    "Há no máximo ~30 palavras por slide de texto.",
    "Cada slide carrega 1 única ideia central.",
    "Pelo menos 1 slide usa screenshot real de produto (não placeholder).",
    "O slide 6 deixa claro que NÃO é proposta de venda.",
    "O CTA final tem duas portas: collab com a empresa citada + lead do mercado geral.",
    "Toda citação tem fonte e ano explícitos.",
]
