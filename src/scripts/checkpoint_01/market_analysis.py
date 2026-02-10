import os
import sys

# Ajuste de PATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from graph_factory import LootGraphFactory
from market_client import MarketClient

def run_market_analysis():
    # 1. Carregar Dados
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
    mob_json_path = os.path.join(base_dir, 'data', 'raw', 'mobs.json')
    
    if not os.path.exists(mob_json_path):
        print(f"Erro: Arquivo {mob_json_path} não encontrado.")
        return

    factory = LootGraphFactory(mob_json_path)
    client = MarketClient()
    
    print("Buscando preços de mercado via GraphQL...")
    prices = client.get_card_prices(50) # O limite máximo da API é 50
    
    # 2. Identificar as cartas mais valiosas do mercado
    top_most_valuables_cards = sorted(prices.items(), key=lambda x: x[1], reverse=True)[:10]
    
    top_profitable_drops = [] 
    
    for card_name, price in top_most_valuables_cards:
        full_card_name = card_name if "Card" in card_name else f"{card_name} Card"
        
        if full_card_name in factory.items:
            drop_of_monsters = []
            for monster in factory.monsters:
                if factory.has_edge(monster, full_card_name):
                    drop_of_monsters.append(monster)
            
            # Adicionamos à lista APÓS verificar todos os monstros para esta carta
            if drop_of_monsters:
                top_profitable_drops.append({
                    'card': full_card_name,
                    'price': price,
                    'monsters': drop_of_monsters
                })        

    print("\n" + "="*60)
    print("📈 ANÁLISE DE MERCADO: MONSTROS MAIS LUCRATIVOS")
    print("="*60)
    
    if not top_profitable_drops:
        print("Nenhuma carta valiosa foi encontrada no seu banco de dados de monstros.")
        print("Dica: Verifique se os nomes das cartas no JSON batem com o mercado.")
    else:
        for entry in top_profitable_drops:
            monster_names = ", ".join(entry['monsters'])
            print(f"💎 Card: {entry['card']:<25} | Preço: {entry['price']:>8.2f} USDC")
            print(f"   ∟ Dropped by: {monster_names}")
            print("-" * 60)

if __name__ == "__main__":
    run_market_analysis()