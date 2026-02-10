# 04 — Grafos (NetworkX) — modelagem e algoritmos

> Última atualização: 2026-02-09

## 1) Modelagem: grafo bipartido Monstro–Item
Criamos um grafo **bipartido**:

- Partição A: monstros (`M_<monster_id>`)
- Partição B: itens (`I_<item_id>`)
- Aresta com peso `p = rate/10000`

## 2) Construção do grafo (snippet)
```python
import pandas as pd
import networkx as nx
from networkx.algorithms import bipartite

drops = pd.read_csv("data/processed/drops.csv")

B = nx.Graph()
for _, r in drops.iterrows():
    m = f"M_{int(r.monster_id)}"
    i = f"I_{int(r.item_id)}"
    B.add_node(m, bipartite=0, label=r.monster_name)
    B.add_node(i, bipartite=1, label=r.item_name)
    B.add_edge(m, i, p=float(r.p), rate=int(r.rate))

monsters_set = {n for n,d in B.nodes(data=True) if d.get("bipartite")==0}
items_set = set(B) - monsters_set
print(len(monsters_set), len(items_set), B.number_of_edges())
```

## 3) Conteúdos da disciplina mapeados
### UNIDADE I — Conceitos e representações
- grau, densidade (em subgrafos), adjacência
- lista de adjacência (NetworkX)
- matriz de adjacência (exportável)

### UNIDADE II — Conectividade
- BFS/DFS em projeção monstro–monstro
- componentes conexos no bipartido e/ou na projeção

```python
import networkx as nx
components = list(nx.connected_components(B))
print("componentes:", len(components), "maior:", len(max(components, key=len)))
```

### UNIDADE III — Otimização e problemas clássicos
- matching máximo no bipartido (emparelhamento)
- projeção monstro–monstro (peso = itens em comum)

```python
from networkx.algorithms import bipartite
Gm = bipartite.weighted_projected_graph(B, monsters_set)

from networkx.algorithms.bipartite import maximum_matching
matching = maximum_matching(B, top_nodes=monsters_set)
```

## 4) Entregáveis
- top-20 itens com maior grau
- top-20 monstros mais “conectados”
- 1 visualização de subgrafo (itens-alvo e monstros relacionados)
- conclusões: o que isso significa para “farmar VIP”
