# Biblioteca de imagens de fundo/produto

`assets/background_library.py` lê uma pasta de imagens reais (screenshots de produto,
fotos de obra, renders BIM) e escolhe a imagem certa para cada slide a partir de
palavras-chave de contexto — sem o usuário precisar apontar o arquivo a cada vez.

## Como ela "entende" a imagem

1. **`manifest.json`** (opcional, na própria pasta de fundos) — mapeia nome do
   arquivo a uma lista de tags. Tem prioridade sobre o nome do arquivo.
   ```json
   {
     "4D.png": ["4d", "cronograma", "planejamento", "timeline"],
     "Quantitativos.png": ["quantitativos", "metricas", "dashboard", "custos"]
   }
   ```
   Para gerar um modelo automático a partir dos arquivos já presentes:
   ```python
   from background_library import BackgroundLibrary
   BackgroundLibrary("/caminho/da/pasta").escrever_manifest_modelo()
   ```
   Isso cria `manifest.json` com as tags auto-detectadas do nome do arquivo —
   edite manualmente para refinar antes do próximo uso.

2. **Tokens do nome do arquivo** — quando não há manifest, ou para arquivos fora
   dele, o nome é normalizado (sem acento, sem extensão, sem números isolados) e
   cada palavra se torna um token de busca.

3. **Match por sobreposição de palavras-chave** — cada slide pede uma imagem com
   `imagem_keywords` (ex: `["4d", "cronograma", "planejamento"]`); a biblioteca
   pontua cada imagem pela interseção de tokens e devolve a de maior score.
   Em empate, evita repetir uma imagem já usada em outro slide do mesmo carrossel.

## Onde colocar as imagens

Pasta default: `assets/backgrounds/` dentro desta skill. Pode ser apontada para
qualquer pasta externa (ex: a pasta sincronizada do Google Drive "Construção
Conectada - Mídias") passando `backgrounds_dir=` para `CarrosselBuilder` e
`BackgroundLibrary`.

## Regra fixa

Se um slide pede imagem real e a pasta não tem nenhuma correspondência, a
renderização **falha com erro explícito** pedindo a imagem — nunca cai para um
placeholder de texto (ver `tom-e-regras.md`, regra 7).
