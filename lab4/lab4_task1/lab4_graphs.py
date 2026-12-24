import matplotlib.pyplot as plt
import networkx as nx


graphs = {
    "graph1": [
        ("v1", "v3"), ("v1", "v7"), ("v2", "v3"), 
        ("v2", "v4"), ("v3", "v4"), ("v3", "v5"), 
        ("v4", "v7"),
    ],
    "graph2": [
        ("v1", "v4"), ("v2", "v4"), ("v2", "v7"),
        ("v3", "v4"), ("v3", "v6"), ("v6", "v7")
    ],
    "graph1_complementary": [
        ("v1", "v5"), ("v1", "v2"), ("v1", "v4"),
        ("v2", "v5"), ("v2", "v7"), ("v3", "v7"),
        ("v4", "v5"), ("v5", "v7"),    
    ],
    "graph_union": [
        ("v1", "v3"), ("v1", "v7"), ("v2", "v3"), 
        ("v2", "v4"), ("v3", "v4"), ("v3", "v5"), 
        ("v4", "v7"),
        ("v1", "v4"), ("v2", "v4"), ("v2", "v7"),
        ("v3", "v4"), ("v3", "v6"), ("v6", "v7"),
    ],
    "graph_ring_sum": [
        ("v1", "v3"), ("v1", "v4"), ("v1", "v7"), 
        ("v2", "v3"), ("v2", "v7"), ("v3", "v5"), 
        ("v3", "v6"), ("v4", "v7"), ("v6", "v7")  
    ],
    "graph2_split": [
        ("v1", "v4"), ("v2", "v4"), ("v2", "v7"),
        ("v3", "v4"), ("v3", "v6\'"), ("v6\"", "v7"),
        ("v6\'", "v6\""),
    ],
    "graph2_contraction": [
        ("v1", "A"), ("v3", "A"), ("v3", "v6"), 
        ("v6", "A"),
    ],
}

pos = {
    "v1": (1, 5),
    "v2": (5, 5),
    "v3": (2, 4),
    "v4": (4, 4),
    "v5": (2, 3),
    "v7": (4, 3),
    "v6": (6, 3),
    "v6\'": (6,3),
    "v6\"": (6,4),
    "A":  (6,5),
}

def draw_and_save_graphs(graphs_dict, positions):
    for name, edges in graphs_dict.items():
        G = nx.Graph()
        G.add_edges_from(edges)
        
        plt.figure(figsize=(6, 4))
        
        nx.draw_networkx_nodes(G, positions, node_size=700, node_color="lightblue")
        nx.draw_networkx_labels(G, positions, font_size=12, font_weight="bold")
        nx.draw_networkx_edges(G, positions, width=2)

        # 0.5 для рамки
        plt.xlim(1-0.5, 6+0.5)
        plt.ylim(3-0.5, 5+0.5)

        filename = f"{name}.png"
        plt.axis("off")  
        
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        plt.close()  
        print(f"Success: {filename}")

draw_and_save_graphs(graphs, pos)