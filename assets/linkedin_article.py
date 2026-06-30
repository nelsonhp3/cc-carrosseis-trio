#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LinkedIn Thought Leadership — Artigo + Resumo de feed
======================================================
NÃO é post promocional. É LIDERANÇA DE PENSAMENTO: um artigo bem fundamentado
que constrói a autoridade de Guilherme Valente como referência em INOVAÇÃO na
construção. A Construção Conectada aparece, no máximo, como credencial discreta
no rodapé — nunca como pitch de venda.

Entrega DOIS textos prontos para colar:
  1. ARTIGO (LinkedIn Articles, ~800-1500 palavras): tese, argumentação, evidência,
     contra-argumento honesto, e uma conclusão que faz pensar.
  2. RESUMO DE FEED (~250 palavras): gancho intelectual que puxa para o artigo.

A POSTURA EDITORIAL é escolhida conforme o tema (tese provocativa / análise de
tendência / ensaio de futuro) — o Gemini decide e justifica.

Roda no Claude Code (rede livre). Notícias/temas vêm da busca web do agente
(--topic) ou o Gemini sugere (--suggest).

SEGURANÇA: chave só via ambiente. export GEMINI_API_KEY="..."  (rotacione se exposta)

Uso:
    export GEMINI_API_KEY=...
    python3 linkedin_article.py --topic "tema/notícia do dia" --out-dir ./artigo
    python3 linkedin_article.py --suggest --out-dir ./artigo
"""
import os, sys, json, argparse, urllib.request

GEMINI_URL = ("https://generativelanguage.googleapis.com/v1beta/"
              "models/gemini-flash-latest:generateContent")

# Identidade autoral — referência em inovação, NÃO vendedor
PERSONA = (
    "Você escreve como Guilherme Valente, uma das vozes de referência em INOVAÇÃO na "
    "construção brasileira. Sua autoridade vem de pensar o setor com profundidade — "
    "industrialização, dados, BIM, produtividade, o atraso digital da construção frente a "
    "outras indústrias. Você fundou a Construção Conectada (consultoria + plataforma BIM/"
    "ConTech, 2024, acelerada pela VetorAG com a Andrade Gutierrez), mas no LinkedIn você é "
    "um PENSADOR do setor, não um vendedor. O leitor é C-level de incorporação/construção (35+)."
)

# Regras editoriais de thought leadership (o oposto de propaganda)
EDITORIAL = (
    "REGRAS DE LIDERANÇA DE PENSAMENTO (inegociáveis):\n"
    "- NÃO faça propaganda. Não cite a Construção Conectada no corpo. Ela pode aparecer só na "
    "  bio-credencial de 1 linha ao final ('Guilherme Valente é founder da Construção Conectada').\n"
    "- Defenda uma TESE clara e sustente com evidência (dados de mercado, comparação com outras "
    "  indústrias, exemplos concretos). Não invente números; atribua de forma genérica quando usar.\n"
    "- Inclua um CONTRA-ARGUMENTO honesto e responda a ele (nuance gera autoridade).\n"
    "- Linguagem de consultoria premium: VGV, ROI, produtividade, industrialização, dados.\n"
    "- Conclusão que faz PENSAR (uma pergunta ou provocação intelectual), não um CTA de venda.\n"
    "- Sem terror, sem urgência artificial, sem clichês de 'transformação digital'.\n"
    "- Português do Brasil, primeira pessoa, tom de quem escreve há anos sobre o tema.\n"
)

POSTURES = {
    "tese": "Tese provocativa: defenda um ponto de vista forte e contraintuitivo.",
    "analise": "Análise/decodificação: explique o que está por trás de uma tendência/notícia.",
    "ensaio": "Ensaio reflexivo: uma visão de futuro do setor, com perspectiva histórica.",
}

def gemini(prompt, api_key, temperature=0.7, max_tokens=2400):
    body = json.dumps({
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": temperature, "maxOutputTokens": max_tokens},
    }).encode("utf-8")
    req = urllib.request.Request(GEMINI_URL, data=body, method="POST")
    req.add_header("Content-Type", "application/json")
    req.add_header("X-goog-api-key", api_key)
    with urllib.request.urlopen(req, timeout=120) as r:
        data = json.loads(r.read().decode("utf-8"))
    return data["candidates"][0]["content"]["parts"][0]["text"].strip()

def suggest_topic(api_key):
    p = (PERSONA + "\n\nSugira UM tema/notícia de hoje no setor de construção/incorporação/"
         "ConTech no Brasil que renda um artigo de liderança de pensamento profundo. "
         "Responda só JSON: {\"topic\":\"...\"} sem markdown.")
    raw = gemini(p, api_key, 0.4, 300).replace("```json", "").replace("```", "").strip()
    return json.loads(raw)["topic"]

def choose_posture(topic, api_key):
    p = (PERSONA + f"\n\nTema: \"{topic}\".\nEscolha a melhor postura editorial entre: "
         "tese, analise, ensaio. Responda só JSON: {\"posture\":\"tese|analise|ensaio\","
         "\"why\":\"1 frase\"} sem markdown.")
    raw = gemini(p, api_key, 0.3, 200).replace("```json", "").replace("```", "").strip()
    d = json.loads(raw)
    if d.get("posture") not in POSTURES:
        d["posture"] = "analise"
    return d

def write_article(topic, posture, api_key):
    p = (PERSONA + "\n\n" + EDITORIAL +
         f"\nPOSTURA: {POSTURES[posture]}\n"
         f"TEMA/GANCHO DO DIA: \"{topic}\".\n\n"
         "Escreva um ARTIGO de LinkedIn (texto puro, sem markdown) de 800 a 1300 palavras. "
         "Estrutura livre, mas com: título forte na 1ª linha; abertura que ancora no tema do "
         "dia; desenvolvimento da tese com evidência; um contra-argumento respondido; "
         "fechamento que provoca reflexão. Última linha: bio-credencial de 1 frase.")
    return gemini(p, api_key, 0.75, 2600)

def write_feed_teaser(topic, posture, article, api_key):
    p = (PERSONA + "\n\nVocê escreveu o artigo abaixo. Agora escreva um RESUMO DE FEED do "
         "LinkedIn (texto puro, ~220-320 palavras) que NÃO entrega tudo: provoca a curiosidade "
         "intelectual e convida a ler o artigo completo. Parágrafos curtos, gancho forte na 1ª "
         "linha, sem propaganda da empresa, terminando com algo como 'Escrevi sobre isso no "
         "artigo completo — link nos comentários.' Inclua 3-5 hashtags do setor.\n\n"
         f"ARTIGO:\n{article[:3500]}")
    return gemini(p, api_key, 0.7, 700)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--topic", help="tema/notícia do dia (se omitido, use --suggest)")
    ap.add_argument("--suggest", action="store_true")
    ap.add_argument("--posture", choices=list(POSTURES), help="forçar postura (senão a skill escolhe)")
    ap.add_argument("--out-dir", default="./artigo_linkedin")
    a = ap.parse_args()
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        sys.exit("ERRO: defina GEMINI_API_KEY no ambiente (export GEMINI_API_KEY=...).")
    topic = a.topic or (suggest_topic(key) if a.suggest else None)
    if not topic:
        sys.exit("Passe --topic \"...\" ou use --suggest.")
    if a.posture:
        posture, why = a.posture, "forçada pelo usuário"
    else:
        d = choose_posture(topic, key); posture, why = d["posture"], d.get("why", "")
    article = write_article(topic, posture, key)
    teaser = write_feed_teaser(topic, posture, article, key)
    os.makedirs(a.out_dir, exist_ok=True)
    open(os.path.join(a.out_dir, "artigo.txt"), "w", encoding="utf-8").write(article + "\n")
    open(os.path.join(a.out_dir, "resumo_feed.txt"), "w", encoding="utf-8").write(teaser + "\n")
    print(f"Tema: {topic}\nPostura: {posture} ({why})")
    print("Arquivos: artigo.txt + resumo_feed.txt em", a.out_dir)

if __name__ == "__main__":
    main()
