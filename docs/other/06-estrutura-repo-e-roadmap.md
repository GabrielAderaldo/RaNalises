# 06 — Estrutura do Repo & Roadmap

> Última atualização: 2026-02-09

## 1) Estrutura recomendada
```
.
├─ data/
│  ├─ raw/
│  │  └─ monsters_YYYY-MM-DD.json
│  └─ processed/
│     ├─ monsters.csv
│     ├─ drops.csv
│     └─ item_values.csv        # opcional (pra modelo em zeny)
├─ notebooks/
│  ├─ 01_stats.ipynb
│  ├─ 02_graphs.ipynb
│  └─ 03_or_simplex.ipynb
├─ src/
│  ├─ etl/
│  │  └─ build_csv.py
│  ├─ stats/
│  ├─ graphs/
│  └─ or/
├─ docs/
│  ├─ 01-visao-geral.md
│  ├─ 02-dados-e-etl.md
│  ├─ 03-analise-estatistica.md
│  ├─ 04-grafos.md
│  ├─ 05-pesquisa-operacional-simplex.md
│  └─ 06-estrutura-repo-e-roadmap.md
├─ requirements.txt
└─ README.md
```

## 2) requirements.txt sugerido
```
pandas
numpy
matplotlib
networkx
ortools
```

## 3) Roadmap (MVP)
- **Dados**: versionar CSVs + script de ETL
- **Estatística**: rankings + probabilidade + Monte Carlo
- **Grafos**: bipartido + projeções + BFS/DFS + matching
- **PO**: PL no OR-Tools + sensibilidade + estimativa de dias até VIP

## 4) Critérios de pronto
- roda do zero com `pip install -r requirements.txt`
- notebooks executam em ordem e geram gráficos
- cada notebook termina com interpretação (não só print)

## 5) Nota de honestidade
Sem preço, “farmar kk” vira “farmar score”.  
Então: ou você preenche `item_values.csv`, ou você roda cenários e mostra sensibilidade.  
E isso é o que separa “trabalho acadêmico” de “chute com confiança”.
