import json
from itu.algs4.graphs.digraph import Digraph

class LootGraphFactory:
    def __init__(self, json_path):
        self.json_path = json_path
        self.monsters = set()
        self.items = set()
        self.edges = [] # Lista de tuplas (mob, item)        
        self._load_data()
        self._build_graph()
    

    def _load_data(self):
        with open(self.json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
            for mob in data:
                mob_name = mob.get('name')
                if mob_name:
                    self.monsters.add(mob_name)
                    
                    for drop in mob.get('drops', []):
                        item_name = drop.get('item_name')
                        if item_name:
                            self.items.add(item_name)
                            self.edges.append((mob_name, item_name))


    def _build_graph(self):
        self.name_to_id = {}
        self.id_to_name = {}
        self.all_names = sorted(list(self.monsters | self.items))
        
        for i, name in enumerate(self.all_names):
            self.name_to_id[name] = i
            self.id_to_name[i] = name
            
        V = self.get_total_vertices()
        self.graph = Digraph(V)
        
        for mob_name, item_name in self.edges:
            mob_id = self.name_to_id[mob_name]
            item_id = self.name_to_id[item_name]
            self.graph.add_edge(mob_id, item_id)

    def get_monster_count(self):
        return len(self.monsters)

    def get_item_count(self):
        return len(self.items)

    def get_total_vertices(self):
        return self.get_monster_count() + self.get_item_count()

    def get_total_edges(self):
        return len(self.edges)

    def get_graph(self):
        return self.graph

    def has_edge(self, monster_name, item_name):
        if monster_name in self.name_to_id and item_name in self.name_to_id:
            mob_id = self.name_to_id[monster_name]
            item_id = self.name_to_id[item_name]
            for neighbor in self.graph.adj(mob_id):
                if neighbor == item_id: return True
        return False