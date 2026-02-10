# 02 — Dados & ETL (Monster DB → CSV)

> Última atualização: 2026-02-09

## 1) O que temos hoje
Dois arquivos processados prontos para uso:

- `data/processed/monsters.csv`  
  **1 linha por monstro** (stats e metadados)
- `data/processed/drops.csv`  
  **1 linha por drop** (monstro→item), com:
  - `rate` (inteiro 0..10000)
  - `p = rate/10000` (probabilidade por kill)

## 2) Dicionário de dados

### monsters.csv (colunas principais)
- `id` (int): id do monstro
- `name` (str): nome
- `type` (str): normal / etc.
- `level` (int)
- `element` (str), `element_level` (int)
- `race` (str)
- `size` (str): Small/Medium/Large
- `hp` (int)
- `base_exp` (float), `job_exp` (float)
- `atk_min`, `atk_max`, `matk_min`, `matk_max`
- `def`, `mdef`
- `modes` (str): flags agregadas
- `attr_*` (int): multiplicadores por elemento (`attr_fire`, `attr_undead` etc.)

### drops.csv (colunas)
- `monster_id` (int)
- `monster_name` (str)
- `item_id` (int)
- `item_name` (str)
- `rate` (int): chance em base 10000
- `p` (float): `rate/10000`

## 3) Como regenerar os CSVs a partir do JSON bruto
Se você tiver o dump bruto (ex.: `data/raw/monsters.json`), o script abaixo reconstrói os CSVs:

```python
import json
import pandas as pd

with open("data/raw/monsters.json","r",encoding="utf-8") as f:
    monsters = json.load(f)

rows, drop_rows = [], []

def modes_to_str(m):
    modes = m.get("modes")
    if isinstance(modes, dict):
        return ",".join([k for k,v in modes.items() if v]) or ""
    if isinstance(modes, list):
        return ",".join(map(str,modes))
    return ""

for m in monsters:
    atk = m.get("attack") or {}
    matk = m.get("magic_attack") or {}
    attr = m.get("mob_attr_fix") or {}

    rows.append({
        "id": m.get("id"),
        "name": m.get("name"),
        "type": m.get("type"),
        "level": m.get("level"),
        "element": m.get("element"),
        "element_level": m.get("element_level"),
        "race": m.get("race"),
        "size": m.get("size"),
        "hp": m.get("hp"),
        "base_exp": m.get("base_exp"),
        "job_exp": m.get("job_exp"),
        "atk_min": atk.get("min"),
        "atk_max": atk.get("max"),
        "matk_min": matk.get("min"),
        "matk_max": matk.get("max"),
        "def": m.get("defense"),
        "mdef": m.get("m_defense"),
        "modes": modes_to_str(m),
        "attr_neutral": attr.get("neutral"),
        "attr_water": attr.get("water"),
        "attr_earth": attr.get("earth"),
        "attr_fire": attr.get("fire"),
        "attr_wind": attr.get("wind"),
        "attr_poison": attr.get("poison"),
        "attr_holy": attr.get("holy"),
        "attr_dark": attr.get("dark"),
        "attr_ghost": attr.get("ghost"),
        "attr_undead": attr.get("undead"),
    })

    for d in (m.get("drops") or []):
        rate = d.get("rate") or 0
        drop_rows.append({
            "monster_id": m.get("id"),
            "monster_name": m.get("name"),
            "item_id": d.get("item_id"),
            "item_name": d.get("item_name"),
            "rate": rate,
            "p": rate/10000.0,
        })

pd.DataFrame(rows).to_csv("data/processed/monsters.csv", index=False)
pd.DataFrame(drop_rows).to_csv("data/processed/drops.csv", index=False)
```

## 4) Como atualizar o dump (quando precisar)
- Preferência: capturar o endpoint XHR/Fetch usado pelo site (via DevTools) e baixar JSON paginado.
- Se houver WAF/anti‑bot: exportar a resposta **pelo próprio browser** (Console) e versionar em `data/raw/`.

## 5) Boas práticas (ética e sanidade)
- Respeite rate limit (sleep entre requisições).
- Evite spam em endpoints.
- Versione o dump com data (`monsters_YYYY-MM-DD.json`) para rastreabilidade.
