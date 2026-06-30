#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ideia-News — Orquestrador do carrossel de opinião do founder
=============================================================
Roda no Claude Code (rede livre). Fluxo:
  1. Coleta os 3 assuntos mais comentados (construção, tech, industrialização,
     economia do setor). Fonte: o agente Claude Code faz a busca web e passa os
     assuntos via --topics, OU este script pede ao Gemini para sugeri-los.
  2. Para cada assunto, pede ao Gemini uma OPINIÃO do founder Guilherme Valente
     no contexto da Construção Conectada (inovação, industrialização, tecnologia).
  3. Monta o spec JSON de um carrossel de 5 slides (capa founder -> 3 ideias -> CTA),
     pronto para o render_carrossel.py.

SEGURANÇA: a chave NUNCA é hardcoded. Defina no ambiente:
    export GEMINI_API_KEY="sua-chave"
Rotacione a chave se ela tiver sido exposta em qualquer lugar.

Uso:
    export GEMINI_API_KEY=...
    python3 ideia_news.py --topics "assunto1" "assunto2" "assunto3" \
        --out spec_ideianews.json
    # ou deixar o Gemini sugerir:
    python3 ideia_news.py --suggest --out spec_ideianews.json
"""
import os, sys, json, argparse, urllib.request

GEMINI_URL = ("https://generativelanguage.googleapis.com/v1beta/"
              "models/gemini-flash-latest:generateContent")

PERSONA = (
    "Você é Guilherme Valente, founder da Construção Conectada (CC), consultoria "
    "que criou em 2024 uma plataforma proprietária de BIM/ConTech, acelerada pela "
    "VetorAG com a Andrade Gutierrez. Sua visão: inovação, industrialização e "
    "tecnologia na construção. Tom: parceria estratégica e autoridade tranquila — "
    "sem terror, sem urgência artificial, sem 'você está perdendo dinheiro'. "
    "Você reconhece a trajetória do setor e oferece uma leitura de futuro."
)

def gemini(prompt, api_key, temperature=0.7):
    body = json.dumps({
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": temperature},
    }).encode("utf-8")
    req = urllib.request.Request(GEMINI_URL, data=body, method="POST")
    req.add_header("Content-Type", "application/json")
    req.add_header("X-goog-api-key", api_key)
    with urllib.request.urlopen(req, timeout=60) as r:
        data = json.loads(r.read().decode("utf-8"))
    return data["candidates"][0]["content"]["parts"][0]["text"].strip()

def suggest_topics(api_key):
    p = (PERSONA + "\n\nListe os 3 assuntos MAIS comentados HOJE no mercado de "
         "construção/incorporação/tecnologia no Brasil que rendem boa opinião sua. "
         "Responda só um JSON: {\"topics\":[\"...\",\"...\",\"...\"]} sem markdown.")
    raw = gemini(p, api_key, 0.4).replace("```json", "").replace("```", "").strip()
    return json.loads(raw)["topics"]

def opinion_for(topic, api_key):
    p = (PERSONA + f"\n\nAssunto em alta: \"{topic}\".\n"
         "Escreva sua opinião curta para um slide de carrossel. Responda só um JSON "
         "(sem markdown): {\"headline\":\"frase-âncora de até 9 palavras\","
         "\"hl\":\"trecho exato da headline p/ destacar\","
         "\"body\":\"2 frases de desenvolvimento, máx 240 caracteres\"}")
    raw = gemini(p, api_key, 0.7).replace("```json", "").replace("```", "").strip()
    return json.loads(raw)

def build_spec(topics, api_key, photo_cover="guilherme_blazer_bracos.jpg",
               photo_cta="guilherme_blazer_aberto.jpg"):
    ideas = [opinion_for(t, api_key) for t in topics]
    slides = [
        {"role": "founder", "photo": photo_cover, "side": "right",
         "kicker": "Ideia-News · O que o mercado comenta",
         "headline": "3 assuntos que movem a construção. Minha leitura sobre cada um.",
         "hl": "Minha leitura",
         "name": "Guilherme Valente", "title": "Founder · Construção Conectada"},
    ]
    for i, (t, idea) in enumerate(zip(topics, ideas), 1):
        slides.append({
            "role": "body", "kicker": f"Assunto {i} · {t[:38]}",
            "headline": idea["headline"], "hl": idea.get("hl", ""),
            "body": idea["body"], "motif": ["dataflow", "gantt", "building"][i - 1],
        })
    slides.append({
        "role": "founder", "photo": photo_cta, "side": "left",
        "kicker": "A leitura da Construção Conectada",
        "headline": "Inovação não substitui o seu método. Ela dá lastro a ele.",
        "hl": "dá lastro",
        "body": "Se algum desses temas é prioridade na sua incorporadora, vamos conversar.",
        "name": "Guilherme Valente", "title": "Founder · Construção Conectada",
    })
    return {"carrosseis": [{
        "palette": "navy", "plan": "Nexus",
        "layer": "Ideia-News · Opinião do Founder",
        "slides": slides,
    }]}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--topics", nargs="*", help="3 assuntos (se omitido, use --suggest)")
    ap.add_argument("--suggest", action="store_true", help="deixar o Gemini sugerir os temas")
    ap.add_argument("--out", default="spec_ideianews.json")
    a = ap.parse_args()
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        sys.exit("ERRO: defina GEMINI_API_KEY no ambiente (export GEMINI_API_KEY=...).")
    topics = a.topics
    if not topics:
        if not a.suggest:
            sys.exit("Passe --topics \"...\" \"...\" \"...\" ou use --suggest.")
        topics = suggest_topics(key)
    topics = topics[:3]
    spec = build_spec(topics, key)
    json.dump(spec, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("Temas:", topics)
    print("Spec salvo em", a.out, "— rode: python3 render_carrossel.py", a.out, "<saida>")

if __name__ == "__main__":
    main()
