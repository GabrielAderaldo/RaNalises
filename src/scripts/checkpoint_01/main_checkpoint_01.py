import os
import sys
import matplotlib.pyplot as plt

# Ajuste de PATH para encontrar a factory na pasta src
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from graph_factory import LootGraphFactory

def generate_report():
    # Definição de Caminhos
    script_dir = os.path.dirname(__file__)
    base_dir = os.path.abspath(os.path.join(script_dir, '..', '..', '..'))
    mob_json_path = os.path.join(base_dir, 'data', 'raw', 'mobs.json')
    report_dir = os.path.join(base_dir, 'reports', 'checkpoint_01')
    report_file = os.path.join(report_dir, 'analise_inferencial.md')
    plot_file = os.path.join(report_dir, 'distribuicao_graus.png')

    if not os.path.exists(mob_json_path):
        print(f"Erro: Arquivo não encontrado em {mob_json_path}")
        return

    # Garante que a pasta de relatórios exista
    os.makedirs(report_dir, exist_ok=True)

    # Inicialização da Fábrica e Processamento
    factory = LootGraphFactory(mob_json_path)
    
    v_mobs = factory.get_monster_count()
    v_items = factory.get_item_count()
    v_total = factory.get_total_vertices()
    e_total = factory.get_total_edges()
    
    # Cálculo de Graus
    grau_list = [len(list(factory.get_graph().adj(factory.name_to_id[m]))) for m in factory.monsters]
    max_grau = max(grau_list) if grau_list else 0
    avg_grau = sum(grau_list) / len(grau_list) if grau_list else 0
    density = e_total / (v_mobs * v_items) if (v_mobs * v_items) > 0 else 0

    # 📈 GERAÇÃO DO GRÁFICO
    plt.figure(figsize=(10, 6))
    plt.hist(grau_list, bins=20, color='skyblue', edgecolor='black', alpha=0.7)
    plt.axvline(avg_grau, color='red', linestyle='dashed', linewidth=1, label=f'Média: {avg_grau:.2f}')
    plt.title('Distribuição de Graus de Saída (Drops por Monstro)')
    plt.xlabel('Grau (Quantidade de Itens no Drop)')
    plt.ylabel('Frequência (Número de Monstros)')
    plt.legend()
    plt.grid(axis='y', alpha=0.3)
    plt.savefig(plot_file)
    plt.close()

    # Estruturação do Relatório (MDX)
    report = f"""# 📊 Relatório de Inferência: Checkpoint 01
**Data da Análise:** 10 de Fevereiro de 2026
**Domínio:** Ecossistema de Drops - Ragnarok Online

## 1. Caracterização da Ordem e Tamanho
A partir da modelagem formal $G = (V, E)$, observamos os seguintes parâmetros fundamentais:
- **Ordem do Grafo ($|V|$):** {v_total} vértices.
    - Conjunto de Monstros ($|V_M|$): {v_mobs}
    - Conjunto de Itens ($|V_I|$): {v_items}
- **Tamanho do Grafo ($|E|$):** {e_total} arestas (relações de incidência).

## 2. Análise de Adjacência e Graus
O grau de saída $d_{{out}}(v)$ representa a cardinalidade do conjunto de drops de cada monstro.
- **Grau Médio ($\bar{{d}}$):** {avg_grau:.2f} itens por monstro.
- **Grau Máximo ($\Delta(G)$):** {max_grau} (O monstro mais "generoso" do conjunto).
- **Densidade ($\delta$):** {density:.6f}
    - *Inferência:* A densidade próxima de zero indica um **Grafo Esparso**.

## 3. Visualização da Topologia
Abaixo, a distribuição de frequências dos graus dos monstros:

![Distribuição de Graus](./distribuicao_graus.png)

## 4. Conclusões Preliminares
A topologia bipartida revela que a rede é composta por {v_mobs} fontes de recursos que alimentam um mercado de {v_items} itens únicos. A baixa densidade sugere que o balanceamento do jogo foca na especialização de rotas de farm, um ponto crítico para o desenvolvimento do nosso Simulador de Builds futuro.
"""

    # Salva o arquivo na pasta de relatórios
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write(report)

    print("-" * 40)
    print(f"✅ Relatório e Gráfico gerados com sucesso!")
    print(f"📂 Pasta: {report_dir}")
    print("-" * 40)

if __name__ == "__main__":
    generate_report()