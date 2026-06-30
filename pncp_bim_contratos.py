"""
pncp_bim_contratos.py
=====================
Consulta contratos e licitações com exigências BIM no PNCP (Portal Nacional
de Contratações Públicas) — totalmente gratuito, sem autenticação.

NOTA SOBRE O DOU / INLabs (pergunta 5 do briefing)
───────────────────────────────────────────────────
O campo artType no XML do INLabs (https://inlabs.in.gov.br) contém o tipo do
artigo publicado no Diário Oficial da União. No DO3 (Seção 3), os valores
mais comuns são:

  artType="Aviso de Licitação"          → edital publicado
  artType="Extrato de Contrato"         → contrato FIRMADO (empresa vencedora já aparece)
  artType="Resultado de Julgamento"     → resultado da licitação
  artType="Retificação"                 → correção de publicação

No "Extrato de Contrato" (artType="Extrato de Contrato"), o texto livre do
artigo contém o padrão:

  CONTRATADA: <Razão Social> - CNPJ: <XX.XXX.XXX/XXXX-XX>
  ou
  CONTRATADA: <Razão Social>, inscrita no CNPJ sob nº <...>

Regex para extrair:
  import re
  PAT_CONTRATADA = re.compile(
      r"CONTRATADA?[:\s]+(.+?)[\.,\n].*?CNPJ[:\s.nº°]*(\d{2}[\.\s]?\d{3}[\.\s]?\d{3}[\.\s\/]?\d{4}-?\d{2})",
      re.IGNORECASE | re.DOTALL,
  )

O INLabs requer cadastro gratuito em https://inlabs.in.gov.br/acesso.php
e autenticação por cookie de sessão (POST /logar.php).
Veja o projeto bim-dou-monitor para implementação completa do cliente INLabs.

Duas abordagens cobertas:

  1. /api/consulta/v1/contratos
     Retorna CONTRATOS FIRMADOS (empresa já vencedora, CNPJ + nome disponíveis).
     Filtragem client-side por categoriaProcesso (obras/engenharia) e keyword BIM
     no objetoContrato.
     Útil para: empresas que já ganharam obras públicas.

  2. /api/consulta/v1/contratacoes/publicacao
     Retorna EDITAIS / LICITAÇÕES (incluindo homologadas com valorTotalHomologado).
     Filtragem client-side por keyword BIM no objetoCompra.
     Para cada edital BIM encontrado, busca o(s) contrato(s) vinculado(s) via
     /api/pncp/v1/orgaos/{cnpj}/contratos/contratacao/{ano}/{seq}.
     Útil para: licitações BIM + empresa que foi contratada.

Documentação oficial da spec OpenAPI:
  https://pncp.gov.br/pncp-consulta/swagger-ui/index.html  (API de consulta)
  https://pncp.gov.br/api/pncp/swagger-ui/index.html       (API de gestão)

Spec JSON:
  https://pncp.gov.br/pncp-consulta/v3/api-docs
  https://pncp.gov.br/pncp-api/v3/api-docs
"""

import re
import time
import json
from datetime import date, timedelta
from typing import Optional
import requests

# ─── Configuração ────────────────────────────────────────────────────────────

BASE_CONSULTA = "https://pncp.gov.br/api/consulta"
BASE_PNCP     = "https://pncp.gov.br/api/pncp"

# Período padrão: últimos 12 meses
DATA_FINAL   = date.today()
DATA_INICIAL = DATA_FINAL - timedelta(days=365)

# Formato de data aceito pela API: yyyyMMdd (sem traços)
def fmt_data(d: date) -> str:
    return d.strftime("%Y%m%d")

# Categorias de processo relevantes para obras (API não filtra por categoria,
# fazemos client-side):
#   7 = Obras
#   9 = Serviços de Engenharia
CATEGORIAS_OBRAS = {7, 9}

# Modalidades de contratação para obras (usadas em /contratacoes/publicacao):
#   4 = Concorrência - Eletrônica
#   5 = Concorrência - Presencial
#   6 = Pregão - Eletrônico (serviços de engenharia leves)
#   9 = Inexigibilidade (projetos BIM de alta complexidade)
MODALIDADES_OBRAS = [4, 5]  # Concorrência é a modalidade canônica para obras

# Keywords BIM para busca no texto do objeto
KEYWORDS_BIM = [
    "BIM",
    "BUILDING INFORMATION MODEL",
    "MODELAGEM DA INFORMAÇÃO DA CONSTRUÇÃO",
    "MODELAGEM BIM",
    "PROJETO BIM",
]

# Tamanho de página: máx 500 para contratos, máx 50 para contratações
PAGE_SIZE_CONTRATOS    = 500
PAGE_SIZE_CONTRATACOES = 50

# Delay entre páginas (segundos) para não sobrecarregar a API
DELAY_ENTRE_PAGINAS = 0.3
# Número máximo de páginas a percorrer por chamada (None = todas)
MAX_PAGINAS = None  # ou ex: 100 para limitar


# ─── Helpers ─────────────────────────────────────────────────────────────────

def _session() -> requests.Session:
    s = requests.Session()
    s.headers.update({
        "Accept": "application/json",
        "User-Agent": "Mozilla/5.0 (compatible; pncp-bim-scraper/1.0)",
    })
    return s


def _contem_bim(texto: Optional[str]) -> bool:
    if not texto:
        return False
    upper = texto.upper()
    return any(kw in upper for kw in KEYWORDS_BIM)


def _paginar_get(session: requests.Session,
                 url: str,
                 params: dict,
                 page_size: int,
                 max_paginas: Optional[int] = None,
                 verbose: bool = True) -> list[dict]:
    """
    Percorre todas as páginas de um endpoint paginado do PNCP.
    Retorna lista acumulada de itens (campo 'data' de cada resposta).
    """
    todos = []
    pagina = 1
    total_paginas = None

    while True:
        params_req = {**params, "pagina": pagina, "tamanhoPagina": page_size}
        resp = session.get(url, params=params_req, timeout=30)
        resp.raise_for_status()
        body = resp.json()

        # Suporte a resposta paginada {data, totalRegistros, totalPaginas, ...}
        # e resposta de lista direta (alguns endpoints legados)
        if isinstance(body, list):
            items = body
            total_paginas = 1
        else:
            items = body.get("data", [])
            if total_paginas is None:
                total_paginas = body.get("totalPaginas", 1)
                total_reg = body.get("totalRegistros", 0)
                if verbose:
                    print(f"  -> {total_reg:,} registros totais | {total_paginas:,} páginas")

        todos.extend(items)

        if verbose:
            print(f"  pág {pagina}/{total_paginas} — {len(todos):,} acumulados")

        if pagina >= total_paginas:
            break
        if max_paginas and pagina >= max_paginas:
            if verbose:
                print(f"  (limite de {max_paginas} páginas atingido)")
            break

        pagina += 1
        time.sleep(DELAY_ENTRE_PAGINAS)

    return todos


# ─── Abordagem 1: Contratos firmados (empresa vencedora direta) ───────────────

def buscar_contratos_bim(
    data_inicial: date = DATA_INICIAL,
    data_final: date = DATA_FINAL,
    cnpj_orgao: Optional[str] = None,
    max_paginas: Optional[int] = MAX_PAGINAS,
    verbose: bool = True,
) -> list[dict]:
    """
    Busca contratos firmados publicados no PNCP em um período.

    Filtra client-side por:
      - categoriaProcesso.id em CATEGORIAS_OBRAS (7=Obras, 9=Serviços de Engenharia)
      - objetoContrato contendo keywords BIM

    Retorna lista de dicts com os campos relevantes.

    Endpoint: GET /api/consulta/v1/contratos
    Autenticação: nenhuma
    Formato de data: yyyyMMdd

    Campos retornados por contrato:
      - niFornecedor: CNPJ (PJ) ou CPF (PF) do fornecedor/vencedor
      - nomeRazaoSocialFornecedor: razão social da empresa vencedora
      - tipoPessoa: "PJ" ou "PF"
      - orgaoEntidade.cnpj / .razaoSocial: órgão contratante
      - orgaoEntidade.esferaId: "M"(municipal), "E"(estadual), "F"(federal)
      - categoriaProcesso.id / .nome: categoria do processo
      - objetoContrato: descrição do objeto
      - valorInicial / valorGlobal: valores em R$
      - dataAssinatura, dataVigenciaInicio, dataVigenciaFim
      - dataPublicacaoPncp: data de publicação no PNCP
      - numeroControlePNCP: identificador único (formato: {CNPJ}-{codUnid}-{seq}/{ano})
      - numeroControlePncpCompra: identificador da licitação de origem
      - unidadeOrgao.ufSigla / .municipioNome / .codigoIbge
    """
    url = f"{BASE_CONSULTA}/v1/contratos"
    params = {
        "dataInicial": fmt_data(data_inicial),
        "dataFinal":   fmt_data(data_final),
    }
    if cnpj_orgao:
        params["cnpjOrgao"] = cnpj_orgao

    if verbose:
        print(f"\n[Contratos] {fmt_data(data_inicial)} → {fmt_data(data_final)}")

    session = _session()
    todos = _paginar_get(session, url, params,
                         page_size=PAGE_SIZE_CONTRATOS,
                         max_paginas=max_paginas,
                         verbose=verbose)

    # Filtro client-side
    resultado = []
    for c in todos:
        cat_id = (c.get("categoriaProcesso") or {}).get("id")
        obj = c.get("objetoContrato") or ""
        info = c.get("informacaoComplementar") or ""
        if cat_id in CATEGORIAS_OBRAS and _contem_bim(obj + " " + info):
            resultado.append(_normalizar_contrato(c))

    if verbose:
        print(f"  -> {len(resultado)} contratos BIM de obras/engenharia encontrados")

    return resultado


def _normalizar_contrato(c: dict) -> dict:
    orgao = c.get("orgaoEntidade") or {}
    unid  = c.get("unidadeOrgao") or {}
    cat   = c.get("categoriaProcesso") or {}
    tipo  = c.get("tipoContrato") or {}
    return {
        # Empresa vencedora
        "fornecedor_cnpj":  c.get("niFornecedor"),
        "fornecedor_nome":  c.get("nomeRazaoSocialFornecedor"),
        "fornecedor_tipo":  c.get("tipoPessoa"),
        # Órgão contratante
        "orgao_cnpj":       orgao.get("cnpj"),
        "orgao_nome":       orgao.get("razaoSocial"),
        "orgao_esfera":     orgao.get("esferaId"),  # M/E/F
        "orgao_poder":      orgao.get("poderId"),   # N/E/J/L/M
        "uf":               unid.get("ufSigla"),
        "municipio":        unid.get("municipioNome"),
        "codigo_ibge":      unid.get("codigoIbge"),
        # Contrato
        "numero_contrato":       c.get("numeroContratoEmpenho"),
        "ano_contrato":          c.get("anoContrato"),
        "tipo_contrato":         tipo.get("nome"),
        "categoria_processo":    cat.get("nome"),
        "objeto":                c.get("objetoContrato"),
        "valor_inicial":         c.get("valorInicial"),
        "valor_global":          c.get("valorGlobal"),
        "data_assinatura":       c.get("dataAssinatura"),
        "data_vigencia_inicio":  c.get("dataVigenciaInicio"),
        "data_vigencia_fim":     c.get("dataVigenciaFim"),
        "data_publicacao_pncp":  c.get("dataPublicacaoPncp"),
        # Identificadores para rastreio
        "numero_pncp":           c.get("numeroControlePNCP"),
        "numero_pncp_compra":    c.get("numeroControlePncpCompra"),
        "url_pncp":              f"https://pncp.gov.br/app/contratos/{c.get('numeroControlePNCP', '')}",
    }


# ─── Abordagem 2: Editais BIM + busca do contrato vinculado ──────────────────

def buscar_editais_bim(
    data_inicial: date = DATA_INICIAL,
    data_final: date = DATA_FINAL,
    modalidades: list[int] = MODALIDADES_OBRAS,
    buscar_contrato_vinculado: bool = True,
    max_paginas_por_modalidade: Optional[int] = MAX_PAGINAS,
    verbose: bool = True,
) -> list[dict]:
    """
    Busca EDITAIS (contratações) publicados no PNCP com keywords BIM no objeto.

    Para cada edital BIM encontrado, opcionalmente busca o contrato firmado
    vinculado, obtendo assim a empresa vencedora.

    Endpoint editais: GET /api/consulta/v1/contratacoes/publicacao
    Endpoint contrato vinculado: GET /api/pncp/v1/orgaos/{cnpj}/contratos/contratacao/{ano}/{seq}

    Parâmetros:
      modalidades: lista de códigos de modalidade (ver MODALIDADES_OBRAS)
      buscar_contrato_vinculado: se True, tenta buscar o contrato firmado.
                                 Requer chamada adicional por edital encontrado.

    Campos do edital (RecuperarCompraPublicacaoDTO):
      - objetoCompra: texto completo do objeto da licitação
      - valorTotalHomologado: valor homologado (preenchido quando concluída)
      - valorTotalEstimado
      - situacaoCompraId / situacaoCompraNome:
          1 = Divulgada no PNCP
          2 = Revogada
          3 = Anulada
      - orgaoEntidade.cnpj / .razaoSocial
      - numeroControlePNCP: {CNPJ}-{codUnidade}-{sequencial}/{ano}
      - modalidadeNome / modoDisputaNome
    """
    session = _session()
    todos_editais = []

    for mod in modalidades:
        url = f"{BASE_CONSULTA}/v1/contratacoes/publicacao"
        params = {
            "dataInicial":                fmt_data(data_inicial),
            "dataFinal":                  fmt_data(data_final),
            "codigoModalidadeContratacao": mod,
        }
        if verbose:
            print(f"\n[Editais] modalidade={mod} | {fmt_data(data_inicial)} → {fmt_data(data_final)}")

        itens = _paginar_get(session, url, params,
                             page_size=PAGE_SIZE_CONTRATACOES,
                             max_paginas=max_paginas_por_modalidade,
                             verbose=verbose)
        todos_editais.extend(itens)

    # Filtro BIM client-side
    bim = [e for e in todos_editais
           if _contem_bim((e.get("objetoCompra") or "") + " " + (e.get("informacaoComplementar") or ""))]

    if verbose:
        print(f"\n[Editais BIM] {len(bim)} editais BIM encontrados em {len(todos_editais):,} total")

    resultado = []
    for edital in bim:
        row = _normalizar_edital(edital)

        if buscar_contrato_vinculado:
            contratos = _buscar_contratos_de_edital(session, edital, verbose=verbose)
            row["contratos_vinculados"] = contratos
            # Para facilitar: adiciona fornecedor do primeiro contrato ao nível raiz
            if contratos:
                row["fornecedor_cnpj"] = contratos[0].get("niFornecedor")
                row["fornecedor_nome"] = contratos[0].get("nomeRazaoSocialFornecedor")
                row["valor_global"]    = contratos[0].get("valorGlobal")

        resultado.append(row)

    return resultado


def _parsear_numero_pncp(numero: str) -> Optional[tuple[str, int, int]]:
    """
    Extrai (cnpj, ano, sequencial) do número de controle PNCP.
    Formato: {CNPJ}-{codUnidade}-{sequencial}/{ano}
    Ex: 76978881000181-1-000090/2025 → ('76978881000181', 2025, 90)
    """
    m = re.match(r"^(\d{14})-\d+-(\d+)/(\d{4})$", numero)
    if not m:
        return None
    cnpj, seq, ano = m.group(1), int(m.group(2)), int(m.group(3))
    return (cnpj, ano, seq)


def _buscar_contratos_de_edital(
    session: requests.Session,
    edital: dict,
    verbose: bool = False,
) -> list[dict]:
    """
    Dado um edital (contratação), busca os contratos firmados vinculados.
    Endpoint: GET /api/pncp/v1/orgaos/{cnpj}/contratos/contratacao/{ano}/{seq}
    """
    numero = edital.get("numeroControlePNCP", "")
    parsed = _parsear_numero_pncp(numero)
    if not parsed:
        return []

    cnpj, ano, seq = parsed
    url = f"{BASE_PNCP}/v1/orgaos/{cnpj}/contratos/contratacao/{ano}/{seq}"
    try:
        resp = session.get(url, params={"pagina": 1, "tamanhoPagina": 50}, timeout=30)
        if resp.status_code == 404:
            return []  # Contrato ainda não publicado
        resp.raise_for_status()
        body = resp.json()
        itens = body.get("data", body) if isinstance(body, dict) else body
        if verbose and itens:
            for c in itens:
                print(f"    Contrato encontrado: {c.get('nomeRazaoSocialFornecedor')} "
                      f"(CNPJ: {c.get('niFornecedor')}) "
                      f"Valor: R$ {c.get('valorGlobal', 0):,.2f}")
        return itens
    except requests.HTTPError:
        return []
    finally:
        time.sleep(DELAY_ENTRE_PAGINAS)


def _normalizar_edital(e: dict) -> dict:
    orgao = e.get("orgaoEntidade") or {}
    unid  = e.get("unidadeOrgao") or {}
    return {
        "orgao_cnpj":              orgao.get("cnpj"),
        "orgao_nome":              orgao.get("razaoSocial"),
        "orgao_esfera":            orgao.get("esferaId"),
        "uf":                      unid.get("ufSigla"),
        "municipio":               unid.get("municipioNome"),
        "codigo_ibge":             unid.get("codigoIbge"),
        "objeto":                  e.get("objetoCompra"),
        "valor_estimado":          e.get("valorTotalEstimado"),
        "valor_homologado":        e.get("valorTotalHomologado"),
        "modalidade":              e.get("modalidadeNome"),
        "situacao":                e.get("situacaoCompraNome"),
        "data_publicacao":         e.get("dataPublicacaoPncp"),
        "data_abertura_proposta":  e.get("dataAberturaProposta"),
        "data_encerramento":       e.get("dataEncerramentoProposta"),
        "numero_pncp":             e.get("numeroControlePNCP"),
        "url_pncp":                f"https://pncp.gov.br/app/editais/{e.get('numeroControlePNCP', '')}",
        # Preenchidos depois ao buscar contrato vinculado
        "fornecedor_cnpj":         None,
        "fornecedor_nome":         None,
        "valor_global":            None,
        "contratos_vinculados":    [],
    }


# ─── Abordagem 3: Resultados por item (vencedor granular) ────────────────────

def buscar_vencedor_por_item(
    cnpj_orgao: str,
    ano_compra: int,
    sequencial_compra: int,
    numero_item: int = 1,
) -> Optional[dict]:
    """
    Retorna o(s) resultado(s) de um item específico de uma contratação.
    Inclui: niFornecedor, nomeRazaoSocialFornecedor, valorTotalHomologado.

    Endpoint: GET /api/pncp/v1/orgaos/{cnpj}/compras/{ano}/{seq}/itens/{n}/resultados
    """
    url = (f"{BASE_PNCP}/v1/orgaos/{cnpj_orgao}/compras"
           f"/{ano_compra}/{sequencial_compra}/itens/{numero_item}/resultados")
    session = _session()
    resp = session.get(url, timeout=30)
    if resp.status_code == 204:
        return None  # Sem resultado ainda
    resp.raise_for_status()
    return resp.json()


# ─── Abordagem 4: Contratos por período + filtro de categoria ────────────────

def buscar_contratos_obras_bim_resumido(
    data_inicial: date = DATA_INICIAL,
    data_final: date = DATA_FINAL,
    max_paginas: int = 20,
    verbose: bool = True,
) -> list[dict]:
    """
    Versão com limite de páginas para uso cotidiano/testes.
    Consulta apenas 20 páginas x 500 = 10.000 contratos e filtra BIM.
    Ajuste max_paginas para cobrir o universo completo (usa mais tempo).

    Para referência: ~2.1M contratos/ano → 4.200 páginas no período de 12 meses.
    """
    return buscar_contratos_bim(
        data_inicial=data_inicial,
        data_final=data_final,
        max_paginas=max_paginas,
        verbose=verbose,
    )


# ─── Utilitários de exportação ───────────────────────────────────────────────

def exportar_csv(dados: list[dict], caminho: str) -> None:
    """Exporta lista de contratos/editais para CSV."""
    import csv
    if not dados:
        print("Nenhum dado para exportar.")
        return
    campos = list(dados[0].keys())
    # Remover campo complexo aninhado
    campos_csv = [c for c in campos if c != "contratos_vinculados"]
    with open(caminho, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=campos_csv, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(dados)
    print(f"Exportado: {caminho} ({len(dados)} registros)")


def exportar_json(dados: list[dict], caminho: str) -> None:
    """Exporta lista para JSON indentado."""
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=2, ensure_ascii=False, default=str)
    print(f"Exportado: {caminho} ({len(dados)} registros)")


# ─── Execução principal ───────────────────────────────────────────────────────

if __name__ == "__main__":
    from datetime import date

    print("=" * 60)
    print("PNCP — Contratos de Obras Públicas com Exigência BIM")
    print(f"Período: {DATA_INICIAL} → {DATA_FINAL}")
    print("=" * 60)

    # ── Modo 1: Contratos firmados (mais direto, mais dados) ──────────────
    print("\n[MODO 1] Contratos firmados com empresa vencedora")
    print("Aviso: período de 12 meses tem ~2.1M contratos totais.")
    print("Usando max_paginas=10 (5.000 contratos) como demonstração.")
    print("Para cobertura completa: max_paginas=None (demora ~30 min)")

    contratos_bim = buscar_contratos_bim(
        data_inicial=DATA_INICIAL,
        data_final=DATA_FINAL,
        max_paginas=10,  # Remova ou aumente para cobertura total
        verbose=True,
    )

    if contratos_bim:
        print(f"\n=== {len(contratos_bim)} Contratos BIM Encontrados ===")
        for c in contratos_bim[:5]:
            print(f"\n  Empresa: {c['fornecedor_nome']} (CNPJ: {c['fornecedor_cnpj']})")
            print(f"  Órgão:   {c['orgao_nome']} ({c['orgao_esfera']}) — {c['municipio']}/{c['uf']}")
            print(f"  Objeto:  {(c['objeto'] or '')[:120]}...")
            print(f"  Valor:   R$ {c['valor_global']:,.2f}" if c['valor_global'] else "  Valor:  N/D")
            print(f"  Assinado: {c['data_assinatura']}")
            print(f"  PNCP:    {c['url_pncp']}")
        exportar_csv(contratos_bim, "contratos_bim_obras.csv")
        exportar_json(contratos_bim, "contratos_bim_obras.json")

    # ── Modo 2: Editais BIM (cobertura mais fácil + vencedor quando disponível) ──
    print("\n[MODO 2] Editais/Licitações com objeto BIM")
    print("Usando max_paginas_por_modalidade=50 por modalidade como demonstração.")

    editais_bim = buscar_editais_bim(
        data_inicial=DATA_INICIAL,
        data_final=DATA_FINAL,
        modalidades=MODALIDADES_OBRAS,             # Concorrência Eletrônica e Presencial
        buscar_contrato_vinculado=True,
        max_paginas_por_modalidade=50,             # 50 x 50 = 2.500 editais por modalidade
        verbose=True,
    )

    if editais_bim:
        print(f"\n=== {len(editais_bim)} Editais BIM Encontrados ===")
        for e in editais_bim[:5]:
            print(f"\n  Órgão:   {e['orgao_nome']} — {e['municipio']}/{e['uf']}")
            print(f"  Objeto:  {(e['objeto'] or '')[:120]}...")
            print(f"  Valor Estimado:   R$ {e['valor_estimado']:,.2f}" if e.get('valor_estimado') else "  Valor Estimado:   N/D")
            print(f"  Valor Homologado: R$ {e['valor_homologado']:,.2f}" if e.get('valor_homologado') else "  Valor Homologado: N/D")
            print(f"  Situação: {e['situacao']}")
            if e.get("fornecedor_nome"):
                print(f"  Vencedor: {e['fornecedor_nome']} (CNPJ: {e['fornecedor_cnpj']})")
            print(f"  PNCP: {e['url_pncp']}")
        exportar_csv(editais_bim, "editais_bim_obras.csv")
        exportar_json(editais_bim, "editais_bim_obras.json")

    print("\nConcluído.")
