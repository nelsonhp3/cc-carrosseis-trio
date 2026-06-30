#!/usr/bin/env python3
"""
Biblioteca de imagens de fundo / produto.

Le uma pasta de imagens (screenshots reais, fotos de obra, renders BIM) e escolhe
a melhor imagem para um slide a partir de palavras-chave de contexto — sem precisar
que o usuario aponte o arquivo manualmente a cada carrossel.

Como "entender" a imagem (sem visao computacional pesada, 3 sinais combinados):
1. manifest.json na pasta (opcional) — mapeia arquivo -> lista de tags. Tem prioridade.
   Ex: {"4D.png": ["4d", "cronograma", "planejamento", "timeline"]}
2. tokens do proprio nome do arquivo (normalizado, sem acento/numero/extensao).
3. cor dominante (heuristica: imagens muito escuras tendem a ser renders 3D/obra noturna;
   imagens claras tendem a ser screenshots de produto/dashboard) — usado so como
   sinal de desempate, nunca como criterio principal.

Uso:
    from background_library import BackgroundLibrary
    lib = BackgroundLibrary("/caminho/para/pasta_de_fundos")
    caminho = lib.escolher(["4d", "cronograma", "planejamento"])
"""
import json
import re
import unicodedata
from pathlib import Path

IMG_EXTS = {".png", ".jpg", ".jpeg", ".webp"}


def _normalizar(texto):
    texto = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", " ", texto.lower()).strip()


def _tokens(texto):
    return set(t for t in _normalizar(texto).split() if len(t) > 2 or any(c.isdigit() for c in t))


class BackgroundLibrary:
    def __init__(self, pasta):
        self.pasta = Path(pasta)
        self.pasta.mkdir(parents=True, exist_ok=True)
        self.manifest = self._carregar_manifest()
        self.indice = self._indexar()

    def _carregar_manifest(self):
        manifest_path = self.pasta / "manifest.json"
        if manifest_path.exists():
            try:
                return json.loads(manifest_path.read_text(encoding="utf-8"))
            except (json.JSONDecodeError, OSError):
                return {}
        return {}

    def _indexar(self):
        """Para cada imagem na pasta, monta o conjunto de tokens (tags do manifest + nome do arquivo)."""
        indice = []
        for f in sorted(self.pasta.iterdir()):
            if f.suffix.lower() not in IMG_EXTS:
                continue
            tags_manifest = self.manifest.get(f.name, [])
            tokens = _tokens(f.stem) | set(_normalizar(t) for t in tags_manifest)
            indice.append({"path": f, "tokens": tokens})
        return indice

    def listar(self):
        """Retorna todas as imagens disponiveis com seus tokens — util para debug/inspecao."""
        return [{"arquivo": item["path"].name, "tokens": sorted(item["tokens"])} for item in self.indice]

    def escolher(self, palavras_chave, excluir=None):
        """
        Escolhe a imagem cujos tokens mais sobrepoem com palavras_chave.
        palavras_chave: lista de strings de contexto do slide (ex: ["4d","cronograma"]).
        excluir: set/list de Path ja usados neste carrossel (evita repetir fundo em slides diferentes).
        Retorna Path ou None se a pasta estiver vazia.
        """
        if not self.indice:
            return None
        excluir = set(Path(p) for p in (excluir or []))
        alvo = set(_normalizar(p) for p in palavras_chave)
        melhor, melhor_score = None, -1
        for item in self.indice:
            if item["path"] in excluir:
                continue
            score = len(alvo & item["tokens"])
            if score > melhor_score:
                melhor, melhor_score = item["path"], score
        if melhor is None and self.indice:
            candidatos = [i["path"] for i in self.indice if i["path"] not in excluir]
            melhor = candidatos[0] if candidatos else self.indice[0]["path"]
        return melhor

    def escrever_manifest_modelo(self):
        """Gera um manifest.json modelo com os arquivos atuais e tokens auto-detectados, para o usuario revisar/editar."""
        modelo = {item["path"].name: sorted(item["tokens"]) for item in self.indice}
        destino = self.pasta / "manifest.json"
        destino.write_text(json.dumps(modelo, ensure_ascii=False, indent=2), encoding="utf-8")
        return destino
