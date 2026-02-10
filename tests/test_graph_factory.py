import unittest
import json
import os
from src.graph_factory import LootGraphFactory

class TestLootGraphFactory(unittest.TestCase):
    def setUp(self):
        # Dados de exemplo para o teste
        self.sample_data = [
            {
                "name": "Poring",
                "drops": [
                    {"item_name": "Jellopy", "rate": 7000},
                    {"item_name": "Apple", "rate": 1000}
                ]
            },
            {
                "name": "Fabre",
                "drops": [
                    {"item_name": "Jellopy", "rate": 5000},
                    {"item_name": "Club", "rate": 500}
                ]
            }
        ]
        self.temp_file = "data/raw/test_mobs.json"
        os.makedirs("data/raw", exist_ok=True)
        with open(self.temp_file, "w") as f:
            json.dump(self.sample_data, f)
        
        self.factory = LootGraphFactory(self.temp_file)

    def test_vertex_counts(self):
        """Verifica se a contagem de monstros e itens únicos está correta (V = M + I)"""
        # Mobs: Poring, Fabre (2)
        # Itens: Jellopy, Apple, Club (3)
        # Total esperado: 5
        self.assertEqual(self.factory.get_monster_count(), 2)
        self.assertEqual(self.factory.get_item_count(), 3)
        self.assertEqual(self.factory.get_total_vertices(), 5)

    def test_edge_count(self):
        """Verifica se o número de arestas (E) está correto"""
        # Poring -> Jellopy, Poring -> Apple
        # Fabre -> Jellopy, Fabre -> Club
        # Total: 4
        self.assertEqual(self.factory.get_total_edges(), 4)

    def test_adjacency(self):
        """Verifica se a estrutura do algs4.Digraph foi criada corretamente"""
        # Aqui testaremos se Poring (vértice) tem conexão com Jellopy
        # Você precisará usar o Digraph da algs4 internamente
        graph = self.factory.get_graph()
        self.assertTrue(self.factory.has_edge("Poring", "Jellopy"))
        self.assertFalse(self.factory.has_edge("Poring", "Club"))

    def tearDown(self):
        if os.path.exists(self.temp_file):
            os.remove(self.temp_file)

if __name__ == "__main__":
    unittest.main()
