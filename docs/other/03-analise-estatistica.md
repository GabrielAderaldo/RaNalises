# 03 — Análise & Estatística (plano + fórmulas)

> Última atualização: 2026-02-09

## 1) Objetivo estatístico do projeto
Transformar `rate`/`p` em respostas quantitativas:

- probabilidade de obter item X em N kills
- expectativa de kills até o primeiro drop
- variância/intervalo de confiança para “quantos drops por dia”
- comparação entre monstros para o mesmo item

## 2) Modelo probabilístico base
Para um item com probabilidade `p` por kill:

- **Binomial** (drops em `n` kills):  
  `E[X] = n*p`  
  `Var[X] = n*p*(1-p)`

- **Pelo menos 1 drop** em `n` kills:  
  `P(X>=1) = 1-(1-p)^n`

- **Geométrica** (kills até o primeiro drop):  
  `E[N] = 1/p`

## 3) Checklist de análises (MVP)
### 3.1 Ranking de “melhor monstro para item X”
- Filtrar `drops.csv` por `item_name`
- Ordenar por `p` desc

### 3.2 Quantos kills preciso para ter 95% de chance?
Resolver: `1-(1-p)^n >= 0.95`  
`n >= ln(0.05) / ln(1-p)` (arredonda para cima)

### 3.3 Simulação Monte Carlo
- simular 10k “dias” com stamina S
- estimar distribuição do total de drops/valor

## 4) Snippets em Python
```python
import numpy as np
import pandas as pd

drops = pd.read_csv("data/processed/drops.csv")

def prob_at_least_one(p, n):
    return 1 - (1 - p) ** n

def n_for_target_prob(p, target=0.95):
    return int(np.ceil(np.log(1-target) / np.log(1-p)))

def expected_kills_until_first(p):
    return np.inf if p <= 0 else 1 / p

def best_monsters_for_item(item_name, top=10):
    df = drops[drops["item_name"].str.lower() == item_name.lower()].copy()
    df["p"] = df["rate"]/10000.0 if "p" not in df else df["p"]
    return df.sort_values("p", ascending=False).head(top)

print(best_monsters_for_item("Jellopy"))
```

## 5) Entregáveis
- gráficos:
  - histograma de `p` por item
  - top-20 itens mais comuns/raros
  - “kills necessários para 95%” (itens-alvo)
- tabelas com ranking e interpretação curta (em português humano)
