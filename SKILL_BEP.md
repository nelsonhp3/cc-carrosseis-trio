---
name: cc-bep-criador
description: >
  Cria BEPs (Planos de Execução BIM) completos e orientativos para empreendimentos
  da Construção Conectada (CC / GVC Aeco). Gera 3 volumes (Pré-Obra, Obra, Pós-Obra)
  mais Orientações Jurídicas BIM, cada um em linguagem simples, com glossário e estrutura
  fácil de ler. Use quando o usuário pedir um BEP, Plano de Execução BIM, documento BIM
  para projetistas/obra/manutenção, ou orientações jurídicas para contratar BIM.
  Triggers: "crie um BEP", "faça o plano de execução BIM", "preciso de um BEP para",
  "documento BIM para projetistas", "BEP pré-obra/obra/pós-obra", "orientações jurídicas BIM".
---

# CC BEP Criador — Skill de Geração do Plano de Execução BIM

## O que esta skill faz

Entrega um **BEP orientativo e profissional** dividido em até 4 documentos:

| Documento | Para quem | Quando usar |
|---|---|---|
| **Vol. I — Pré-Obra** | Projetistas, BIM Manager, Contratante | Início do projeto, antes da modelagem |
| **Vol. II — Obra** | Construtora, Engenheiro de Campo, Planejamento | Início da obra, quando recebe os modelos |
| **Vol. III — Pós-Obra** | Gestor Predial, Equipe de Manutenção | Entrega da obra, início da operação |
| **Orientações Jurídicas** | Advogado do Contratante, Jurídico das Empresas | Antes de assinar contratos com BIM |

---

## Princípios inegociáveis do BEP gerado

```
ORIENTATIVO, não regulamentar:
  "Recomendamos"  →  nunca "É obrigatório"
  "Sugerimos"     →  nunca "Deverá"
  "Boa prática"   →  nunca "Será exigido"
  (exceto quando citar norma diretamente: ABNT, Decreto)

LINGUAGEM SIMPLES:
  - Frases ≤ 20 palavras
  - Voz ativa
  - Todo jargão técnico explicado na primeira ocorrência
  - Glossário ao início de cada volume

ESTRUTURA ESCANEÁVEL:
  - Parágrafo-resumo no início de cada capítulo
  - Bullet points para listas ≥ 3 itens
  - Tabelas para comparações e matrizes
  - Boxes de destaque para boas práticas e alertas
  - Checklists com [ ] para ações verificáveis

EXEMPLOS CONCRETOS:
  - Pelo menos 1 exemplo real por seção
  - Contextualizados para o empreendimento informado
```

---

## Fluxo de produção

### 1. Coletar contexto do projeto

Conduza a entrevista com as perguntas abaixo. Todas as que têm ★ são obrigatórias.

**BLOCO 1 — EMPREENDIMENTO**

1. ★ Nome do empreendimento
2. ★ Tipo: residencial / comercial / industrial / infraestrutura / saúde / educação / misto / outro
3. ★ Localização (cidade — estado)
4. Área em m² (ou extensão em km para infraestrutura)
5. Valor estimado
6. Descrição em 2-4 linhas (pavimentos, uso, características)
7. ★ Nome do Proprietário / Contratante

**BLOCO 2 — DOCUMENTOS NECESSÁRIOS**

8. ★ Quais volumes gerar? (todos / Vol.I / Vol.II / Vol.III / Jurídico / combinação)
9. Data de início da fase atual
10. Data prevista de conclusão

**BLOCO 3 — EQUIPE**

11. ★ Disciplinas de projeto (Arquitetura, Estrutura, MEP, Hidráulica, etc.)
12. BIM Manager: nome e empresa (ou "A definir")
13. ★ Maturidade BIM da equipe: Iniciante / Em transição / Intermediário / Avançado

**BLOCO 4 — TECNOLOGIA**

14. ★ Softwares de autoria BIM (Revit, ArchiCAD, Tekla, etc.)
15. Software de coordenação/compatibilização (Navisworks, Solibri, etc.)
16. Ambiente de Dados Comum — CDE (ACC/BIM360, Procore, SharePoint, outro, a definir)
17. LOD esperado para entrega final (200 / 300 / 350 / 400 / 500 / depende da disciplina)

**BLOCO 5 — OBJETIVOS E PÓS-OBRA**

18. Objetivos BIM: compatibilização / 4D / 5D / comunicação com cliente / conformidade / FM / sustentabilidade
19. Sistema de FM pós-obra (nome do sistema, ou "a definir", ou "não aplicável")
20. Observações adicionais (requisitos específicos do contratante, particularidades)

Se o usuário já forneceu parte dessas informações no pedido, use-as e pergunte apenas o que falta.
Se o usuário quiser um BEP genérico/template sem projeto específico, gere com dados exemplo e sinalize claramente.

---

### 2. Gerar cada volume solicitado

Para cada volume, siga rigorosamente a estrutura abaixo.

---

#### VOLUME I — PRÉ-OBRA

**Audiência:** Projetistas, BIM Manager, Contratante
**Quando:** Antes do início da modelagem
**Tom:** Colaborativo, de parceria entre equipes

```
# Plano de Execução BIM — Pré-Obra
## [Nome do Empreendimento] | Volume I

## Como Usar Este Documento
  [Para quem é / quando consultar / como navegar]

## Glossário do Volume I
  [12-15 termos com definições em 1-2 linhas simples]

## Capítulo 1 — Apresentação do Empreendimento
  1.1 Identificação
  1.2 Objetivos BIM do empreendimento
  1.3 Normas e referências adotadas

## Capítulo 2 — Equipe e Responsabilidades
  2.1 Estrutura da equipe BIM
  2.2 Contatos por função
  2.3 Matriz RACI (tabela Atividade × Papel BIM)
  2.4 Fluxo de escalada

## Capítulo 3 — Ambiente de Dados Comum (ADA)
  3.1 Plataforma adotada e acesso
  3.2 Estrutura de pastas
  3.3 Estados de revisão (WIP → Publicado)
  3.4 Convenção de nomenclatura de arquivos
  BOX: "Nunca envie modelos por e-mail — use o ADA"

## Capítulo 4 — Requisitos de Modelagem
  4.1 LOD por disciplina e fase (tabela)
  4.2 Origem, coordenadas e unidades
  4.3 Dados não-geométricos obrigatórios por disciplina
  4.4 O que não modelar (evitar supermodelagem)

## Capítulo 5 — Softwares e Formatos de Arquivo
  5.1 Software de autoria por disciplina
  5.2 Software de coordenação
  5.3 Formatos de entrega (IFC, RVT, PDF, DWG)

## Capítulo 6 — Usos BIM no Projeto
  [Para cada uso BIM selecionado: descrição, responsável, software, fase, entregável]

## Capítulo 7 — Coordenação e Reuniões BIM
  7.1 Kick-off BIM: pauta e frequência
  7.2 Reuniões de compatibilização
  7.3 Protocolo de detecção de conflitos
  7.4 Critérios de prioridade de clashes
  7.5 Fluxo de resolução
  BOX: "Uma reunião de compatibilização bem conduzida resolve em horas o que custaria semanas em obra"

## Capítulo 8 — Entregas e Cronograma BIM
  8.1 Tabela de entregas (Marco / Disciplinas / LOD / Formato / Data)
  8.2 Processo de revisão e aprovação
  8.3 Checklist de entrega

## Capítulo 9 — Gestão de Mudanças
  9.1 Como registrar mudanças no modelo
  9.2 Quem autoriza
  9.3 Rastreabilidade de revisões

## Anexo A — Matriz de Responsabilidades Detalhada
## Anexo B — Checklist de Entrega de Modelo (com [ ])
## Anexo C — Convenção de Nomenclatura de Arquivos
```

---

#### VOLUME II — OBRA

**Audiência:** Engenheiro de campo, mestre de obras, planejamento, construtora
**Quando:** Recebimento dos modelos para construção, ao longo da obra
**Tom:** Prático, direto, de canteiro

```
# Plano de Execução BIM — Obra
## [Nome do Empreendimento] | Volume II

## Como Usar Este Documento
  [Relação com o Vol.I / quem lê / como usar no dia a dia]

## Glossário do Volume II
  [Termos de canteiro: as-built, RFI, clash em campo, 4D, não-conformidade]

## Capítulo 1 — Transição Projeto → Obra
  1.1 O que a construtora recebe (lista de modelos)
  1.2 Verificação de recebimento
  1.3 Reunião de transição BIM
  1.4 BIM da obra vs. BIM do projeto (quem é quem)
  BOX: "Antes de iniciar, confira se os modelos passaram pela compatibilização final"

## Capítulo 2 — Usos BIM na Obra
  2.1 Planejamento 4D
  2.2 Extração de quantitativos 5D
  2.3 Compatibilização em campo
  2.4 Visualização e comunicação com equipe
  2.5 Controle de qualidade com BIM

## Capítulo 3 — Gestão de RFIs com BIM
  [Fluxo, prazo de resposta, como vincular ao modelo, tabela de RFI]

## Capítulo 4 — Atualização do Modelo Durante a Obra
  [Quem atualiza, quando, controle de versão, o que não mudar sem aprovação]

## Capítulo 5 — Segurança com BIM
  [4D para planejamento de acesso, identificação de riscos]

## Capítulo 6 — Gestão de Mudanças em Obra
  [Tipos de mudança, quem autoriza, registro no ADA]

## Capítulo 7 — Protocolo de As-Built
  [O que é diferente do as-built 2D, quem faz, tecnologias, cronograma]

## Capítulo 8 — Reuniões BIM de Obra
  [Pauta semanal, indicadores, registro de decisões]

## Capítulo 9 — Entrega Final (Obra → Pós-Obra)
  [Checklist do modelo as-built, prazo, quem valida]

## Anexo A — Fluxo de Não-Conformidade (diagrama em texto)
## Anexo B — Checklist de As-Built por Disciplina
## Anexo C — Modelo de Registro de RFI
## Anexo D — Checklist Semanal de BIM em Obra (com [ ])
```

---

#### VOLUME III — PÓS-OBRA E MANUTENÇÃO

**Audiência:** Gestor predial, equipe de manutenção, proprietário
**Quando:** Entrega da obra, início da operação
**Tom:** Acessível para quem não é modelador — foco em como USAR o modelo

```
# Plano de Execução BIM — Pós-Obra e Manutenção
## [Nome do Empreendimento] | Volume III

## Como Usar Este Documento
  [Para quem / quando / por que é diferente de um manual de manutenção comum]

## Glossário do Volume III
  [Termos de FM: COBie, ativo, CMMS, ciclo de vida, garantia, BIM 7D]
  BOX: "Você não precisa saber modelar para usar o modelo BIM — há aplicativos gratuitos para visualização"

## Capítulo 1 — Recebimento do Modelo As-Built
  [O que está sendo entregue, como verificar, prazo de aceite, o que fazer se encontrar inconsistências]

## Capítulo 2 — Acesso e Gestão do Modelo
  [Onde está, quem pode acessar, softwares de visualização gratuitos, backup]
  BOX: "Use o Autodesk Viewer ou BIMvision — ambos gratuitos — para consultar o modelo sem precisar do Revit"

## Capítulo 3 — Ativos Cadastrados no Modelo
  3.1 Equipamentos mecânicos (AVAC, bombas, elevadores)
  3.2 Instalações elétricas
  3.3 Instalações hidráulicas e SPDA
  3.4 Estrutura
  3.5 COBie — planilha de ativos

## Capítulo 4 — Manutenção Preventiva com BIM
  [Como o modelo apoia o planejamento, rotina de atualização, integração com CMMS]

## Capítulo 5 — Ciclo de Vida dos Ativos
  [Tabela de vida útil por sistema, como planejar substituições, auditoria periódica]

## Capítulo 6 — Reformas e Intervenções
  [Consultar modelo ANTES de qualquer perfuração/demolição, fluxo de reforma com BIM]
  BOX: "Uma perfuração no lugar errado pode custar mais que uma semana de obra. Consulte o modelo primeiro"

## Capítulo 7 — Emergências e Contingência
  [Como usar o modelo em emergências, rotas de escape, válvulas de corte no modelo]

## Capítulo 8 — Atualização do Modelo ao Longo da Vida Útil
  [Frequência, eventos que disparam atualização, como contratar atualização do modelo]

## Anexo A — Checklist de Recebimento do Modelo As-Built (com [ ])
## Anexo B — Tabela de Ativos Críticos (template)
## Anexo C — Plano de Atualização do Modelo (template de registro)
```

---

#### ORIENTAÇÕES JURÍDICAS BIM

**Audiência:** Advogado do contratante, jurídico das empresas contratadas
**Quando:** Antes de assinar contratos com projetistas, construtora, modeladora ou consultor BIM
**Tom:** Jurídico-técnico, com cláusulas sugeridas prontas para adaptar

```
# Orientações Jurídicas para Contratação BIM
## [Nome do Empreendimento]

## Como Usar Este Documento (Para o Advogado)
  [Este doc é orientativo / cada cláusula é sugestão / fundamento legal]

## Glossário Jurídico BIM
  [Termos técnicos com tradução jurídica: BEP, modelo BIM, ADA, as-built, LOD, EIR]

## Seção 1 — Conceitos Jurídicos Fundamentais
  1.1 O modelo BIM como obra intelectual (Lei 9.610/1998)
  1.2 Responsabilidade civil no BIM (por disciplina)
  1.3 Aceite formal de entregas BIM

## Seção 2 — Contrato com Projetistas
  2.1 Cláusula de escopo BIM (texto sugerido)
  2.2 Softwares e formatos — cláusula
  2.3 Propriedade intelectual dos modelos
  2.4 Responsabilidades do projetista BIM
  2.5 Penalidades e não-conformidades

## Seção 3 — Contrato com a Construtora
  3.1 Obrigações BIM da construtora
  3.2 Cláusula de as-built BIM (texto sugerido completo)
  3.3 Recebimento da obra com BIM
  3.4 Subcontratação de modelagem

## Seção 4 — Contrato de Serviços de Modelagem BIM
  4.1 Quando contratar modelagem separada
  4.2 Escopo e propriedade do modelo
  4.3 Confidencialidade
  4.4 SLA de serviço

## Seção 5 — Propriedade Intelectual e Dados
  5.1 Licença do ADA e continuidade de acesso
  5.2 LGPD e dados pessoais no ADA
  5.3 Segurança de informações

## Seção 6 — Resolução de Disputas Técnicas BIM
  6.1 Mediação técnica especializada
  6.2 O BEP como evidência contratual
  6.3 Perito técnico BIM

## Anexo J-1 — Glossário Jurídico BIM Completo
## Anexo J-2 — Checklist de Cláusulas por Tipo de Contrato (tabela)
## Nota Final ao Advogado (fundamentos normativos)
```

---

### 3. Regras de postura e linguagem — inegociáveis

**Em todos os volumes:**

```
USE:                                          EVITE:
"Recomendamos que a equipe..."           →   "A equipe deverá..."
"Uma boa prática é atualizar..."         →   "É obrigatório atualizar..."
"Sugerimos reuniões semanais de..."      →   "Ficam estabelecidas reuniões..."
"O Coordenador orienta a equipe..."      →   "Fica determinado ao Coordenador..."
"Identificamos este risco e sugerimos..."→   "Fica proibido o uso de..."
```

**Nos Boxes de destaque:**
- Fundo diferenciado, bordas marcadas
- Máximo 4 linhas
- Frases curtas, linguagem coloquial profissional
- Sempre com um insight prático, não uma regra

**Nos Checklists ([ ]):**
- Itens em ordem lógica de execução
- Cada item: 1 ação verificável, 1 responsável implícito
- Não misturar checklists de fases diferentes

---

### 4. Sanity check antes de entregar

- [ ] Cada volume tem "Como Usar Este Documento" no início?
- [ ] Cada volume tem Glossário com 12-15 termos?
- [ ] Cada capítulo começa com parágrafo-resumo?
- [ ] Há pelo menos 1 Box de destaque por capítulo?
- [ ] Tabelas com cabeçalho em todos os capítulos onde cabe?
- [ ] Checklists com [ ] nos Anexos?
- [ ] Linguagem orientativa (não regulamentar) em todo o documento?
- [ ] Todo jargão técnico explicado na 1ª ocorrência?
- [ ] Nenhum capítulo com mais de 600 palavras sem subdivisão?
- [ ] Orientações Jurídicas têm cláusulas sugeridas com texto literal?

---

## Arquivos do agente Python (para geração de DOCX)

```bash
# Entrevista interativa completa → gera todos os documentos DOCX:
cd /Users/valente/cc-carrosseis-trio/bep
export ANTHROPIC_API_KEY="sua-chave"
python3 bep_agent.py

# Re-gerar com contexto salvo (pula entrevista):
python3 bep_agent.py --from-json bep_output/MeuProjeto/contexto_projeto.json

# Gerar só Vol.I e Jurídico, usando Sonnet (mais rápido):
python3 bep_agent.py --from-json ctx.json --volumes 2,5 --model claude-sonnet-4-6
```

## Referências utilizadas na construção deste sistema

1. Penn State BIM Execution Planning Guide V2.2 — bim.psu.edu
2. NIBS BEP Standard V4 — nibs.org/nbims/v4/bep
3. BIMForum BXP Guide 2020 — bimforum.org
4. NATSPEC BEP Templates — bim.natspec.org
5. ABDI/BIMBR Guia Vol.1 — plataformabimbr.abdi.com.br
6. ABDI Guia 04 — Contratação de Projetos BIM
7. DNIT CRT-BIM 2024 — gov.br/dnit
8. ABNT NBR ISO 19650 partes 1, 2 e 3
9. HFW Legal Guide — Incorporating BIM into Contracts (2024)
10. Decreto Federal 10.306/2020 — BIM obrigatório em obras federais
