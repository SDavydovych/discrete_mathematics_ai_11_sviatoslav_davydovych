import matplotlib.pyplot as plt
import networkx as nx

graph = {
    "MAIN": [
    ("1", "2", 4),
    ("1", "3", 3),
    ("1", "4", 2),
    ("2", "5", 7),
    ("2", "7", 6),
    ("3", "5", 5),
    ("3", "6", 4),
    ("4", "6", 2),
    ("4", "7", 1),
    ("5", "8", 5),
    ("5", "9", 3),
    ("6", "8", 7),
    ("6", "10", 1),
    ("7", "9", 4),
    ("7", "10", 2),
    ("8", "11", 4),
    ("9", "11", 7),
    ("10", "11", 3),
    ],
}

pos = {
    "1":  (1, 2),
    "2":  (2, 3),
    "3":  (2, 2),
    "4":  (2, 1),
    "5":  (3, 3),
    "6":  (3, 2),
    "7":  (3, 1),
    "8":  (4, 3),
    "9":  (4, 2),
    "10": (4, 1),
    "11": (5, 2),
}

seq = [
    ("4", "7", 1),
    ("6", "10", 1),
    ("1", "4", 2),
    ("4", "6", 2),
    ("1", "3", 3),
    ("5", "9", 3),
    ("10", "11", 3),
    ("1", "2", 4),
    ("7", "9", 4),
    ("8", "11", 4)
]

def draw_and_save_graphs(sequence, positions):
    n = len(sequence)
    for i in range(n):
        edges = sequence[0:i+1]
        G = nx.Graph()
        G.add_weighted_edges_from(edges)
        
        plt.figure(figsize=(6, 4))
        
        nx.draw_networkx_nodes(G, positions, node_size=300, node_color="lightblue")
        nx.draw_networkx_labels(G, positions, font_size=12, font_weight="bold")
        nx.draw_networkx_edges(G, positions, width=2, node_size=300, node_shape="o")

        edge_labels = nx.get_edge_attributes(G, "weight")
        nx.draw_networkx_edge_labels(
            G, 
            pos, 
            edge_labels=edge_labels, 
            font_size=8,        
            rotate=False,
            label_pos=0.35,  
        )

        # 0.5 для рамки
        plt.xlim(1-0.5, 6+0.5)
        plt.ylim(1-0.5, 3+0.5)

        filename = f"step{i+1}.png"
        plt.axis("off")  
        
        plt.savefig(filename, dpi=150, bbox_inches='tight')
        plt.close()  
        print(f"Success: {filename}")

draw_and_save_graphs(seq, pos)