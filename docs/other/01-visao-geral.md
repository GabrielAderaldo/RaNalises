# 01 — Visão Geral do Projeto (Ragnarok Landverse Planner)

> Última atualização: 2026-02-09  
> Stack decidida: **Python + pandas/numpy/matplotlib + NetworkX + OR-Tools (GLOP Simplex)**  
> Dataset base: `data/processed/monsters.csv` e `data/processed/drops.csv`

## 1) O que é isso?
Um projeto “guarda‑chuva” que usa o **Ragnarok Landverse America** como laboratório para **3 cadeiras**:

1. **Pesquisa Operacional** → modelagem em Programação Linear (Simplex), análise de sensibilidade, (opcional: inteiros/Branch-and-Bound).
2. **Grafos** → modelagem e algoritmos em grafos (bipartido, projeções, BFS/DFS, caminhos, componentes, matching, etc).
3. **Análise e Estatística** → probabilidade/esperança/variância, simulação Monte Carlo e métricas de incerteza.

Sim: o objetivo prático é “farmar **kk** (milhões de zeny) até pagar **VIP**”. Não: isso não é desculpa pra viciar — é **metodologia**. 😄

## 2) Decisões que já estão fechadas
- Linguagem: **Python** (para ficar alinhado com as libs usadas em aula).
- Otimização: **OR-Tools** com solver **GLOP** (Simplex).
- Grafos: **NetworkX**.
- Dados: extraídos do Monster DB e normalizados em CSV:
  - `monsters.csv`: 2432 monstros (1 linha por monstro)
  - `drops.csv`: 10910 drops (1 linha por relação monstro→item)
- Probabilidade de drop: `p = rate / 10000`.

## 3) Perguntas que o projeto precisa responder (MVP)
### Estatística
- “Qual a probabilidade de cair pelo menos 1 item X em N kills?”
- “Quantos kills espero até dropar X?”
- “Qual monstro maximiza a chance por stamina de obter o item X?”

### Grafos
- “Itens ‘centrais’ (comuns) vs raros no grafo Monstro–Item.”
- “Clusters de monstros por drops compartilhados (projeção monstro‑monstro).”
- “Matching: emparelhar monstros e itens para uma seleção ‘sem repetir’ (didático).”

### Pesquisa Operacional
- “Como alocar stamina (kills) entre monstros para maximizar retorno esperado?”
- “Quantos dias para atingir C zeny (C = custo do VIP em kk)?”
- “Sensibilidade: se preços/probabilidades variam, muda o plano ótimo?”

## 4) Limitações (pra não prometer milagre)
- O dataset atual tem **taxas de drop**, mas não traz **preços** dos itens.  
  Então o primeiro modelo de PO começa com duas opções:
  - **(A) Modelo por ‘raridade’** (não precisa preço).
  - **(B) Modelo por ‘zeny’** usando uma tabela `item_values.csv` preenchida por você (NPC ou mercado).

## 5) Entregáveis sugeridos (para apresentar)
- Um relatório curto por cadeira (ou 1 relatório dividido em 3 capítulos):
  - Capítulo 1: Estatística (teoria + resultados + gráficos)
  - Capítulo 2: Grafos (modelagem + algoritmos + achados)
  - Capítulo 3: PO (modelo PL + solução Simplex + sensibilidade)
- Repositório reproduzível com scripts e dataset versionado.

## 6) Convenções de pasta (resumo)
Veja `06-estrutura-repo-e-roadmap.md` para a árvore completa.
