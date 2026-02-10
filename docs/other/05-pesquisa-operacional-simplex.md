# 05 — Pesquisa Operacional (Simplex) — “farmar kk até VIP”

> Última atualização: 2026-02-09  
> Solver: **OR-Tools (GLOP / Simplex)**

## 1) A ideia do modelo (PL)
Variáveis de decisão:
- `x_m >= 0`: número de kills do monstro `m` no dia

Restrição de recurso (stamina):
- `sum_m x_m <= S`

Objetivo:
- maximizar retorno esperado por dia

## 2) Como definir o “retorno” (duas versões)
### Versão A — Em zeny (precisa `item_values.csv`)
Crie `data/processed/item_values.csv` com:
- `item_id,value_zeny`

Então:
- `EV(m) = sum_i p(m,i) * value(i)`
- objetivo: `max sum_m EV(m) * x_m`

### Versão B — Em “raridade” (não precisa preço)
- `score(i) = -log(p_i)` (ou outro score)
- `EV_rar(m) = sum_i p(m,i) * score(i)`
- objetivo: `max sum_m EV_rar(m) * x_m`

## 3) Código OR-Tools (GLOP)
```python
import pandas as pd
import numpy as np
from ortools.linear_solver import pywraplp

monsters = pd.read_csv("data/processed/monsters.csv")
drops = pd.read_csv("data/processed/drops.csv")

d = drops.copy()
d["p"] = d["rate"]/10000.0 if "p" not in d else d["p"]
d["rarity_score"] = -np.log(d["p"].clip(lower=1e-9))
ev = d.groupby("monster_id").apply(lambda g: (g["p"] * g["rarity_score"]).sum())
ev_map = ev.to_dict()

S = 2000
XPmin = 200_000
base_exp = dict(zip(monsters["id"].astype(int), monsters["base_exp"].fillna(0).astype(float)))

solver = pywraplp.Solver.CreateSolver("GLOP")
x = {}

for mid in monsters["id"].astype(int):
    x[mid] = solver.NumVar(0.0, solver.infinity(), f"x_{mid}")

solver.Add(sum(x.values()) <= S)
solver.Add(sum(base_exp[mid] * x[mid] for mid in x) >= XPmin)

solver.Maximize(sum(ev_map.get(mid, 0.0) * x[mid] for mid in x))

solver.Solve()

plan = [(mid, x[mid].solution_value()) for mid in x if x[mid].solution_value() > 1e-6]
plan.sort(key=lambda t: t[1], reverse=True)
print(plan[:10])
```

## 4) Dias até VIP
Se o custo do VIP é `C` zeny e o retorno ótimo por dia é `Z*`:
- `dias ~= ceil(C / Z*)`

## 5) Sensibilidade (para tirar nota)
- variar `XPmin` e observar trade-off
- variar `S`
- se usar preços: variar valores e ver mudança do plano ótimo
