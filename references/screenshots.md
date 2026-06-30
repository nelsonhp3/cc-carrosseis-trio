# Catálogo de Screenshots Reais da Plataforma CC

Screenshots reais da plataforma, em `assets/screenshots/`, usados como **prova de produto**
no slide de mockup (campo `shot` do spec). **Cada carrossel precisa de pelo menos um.**

| Arquivo | Módulo CC | Projeto | O que mostra | Eixos que prova |
|---|---|---|---|---|
| `quantitativos_ag.png` | QTDS | WTELB (subestação) | Quantitativos por elemento: disciplina, área, perímetro, volume, TAG | Governança/Financeiro (extração→custo) |
| `materiais_ag.png` | GMAT | WTELB | BOM × RQM × Pedido × Estoque, status de compra/recebimento, link RQM | Governança/Suprimentos |
| `compat_emccamp.png` | Compatibilização | Intendente Magalhães (EMCCAMP) | Clashes por disciplina, Norma BIM, severidade alto/baixo | Qualidade/Auditoria |
| `docs_jhsf.png` | Compatibilização/Issues | São Paulo Surf Club (JHSF) | Issues com status, prioridade, atribuição, histórico de edições | Qualidade/Governança documental |
| `planej_ag_gantt.png` | 4D | TBARC (power island) | Timeline semanal + modelo colorido por status + EAP com desvio | Eficiência/Prazo |
| `planej_ag_curvas.png` | 4D | TBARC | Curva S: base/previsto/realizado mensal e acumulado | Eficiência/Prazo; Captação (previsibilidade p/ banco) |
| `planej_betel.png` | 4D | Prédio Belvedere (Betel) | Planejamento semanal por pavimento, status/atraso, vínculo 3D | Eficiência/Prazo (incorporadora vertical) |
| `virtual_hospital.png` | Visualização | Hospital Edmundo Vasconcelos | Empreendimento no contexto urbano real (entorno, vias, massas) | Captação/ESG; apresentação ao investidor |

## Como referenciar no spec

No slide de papel `mockup`, adicione:

```json
{ "role": "mockup", "kicker": "...", "headline": "...", "body": "...",
  "shot": "quantitativos_ag.png",
  "frame_title": "CC · QTDS · QUANTITATIVOS" }
```

`frame_title` aparece na barra de título da moldura de janela (mono, uppercase).
O engine escala e recorta o screenshot para caber na janela com cantos arredondados,
barra de título com três dots (o terceiro em cor de acento) e borda de acento.

## Regra de coerência

Escolha o screenshot pelo **eixo do carrossel**, não por estética. Um carrossel de prazo usa
um screenshot de 4D; um de captação usa visualização/contexto ou curva S; um de governança usa
QTDS/GMAT/compatibilização. Nunca repita o mesmo screenshot nos 3 carrosséis de um lote.
