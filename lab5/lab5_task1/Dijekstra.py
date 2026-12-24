import os
import matplotlib.pyplot as plt
import networkx as nx

# Граф (список суміжності з вагами ребер)[cite: 1]
graph = {
    1: [(2, 7), (7, 4)],
    2: [(1, 7), (3, 4), (8, 1)],
    3: [(2, 4), (4, 1), (9, 2)],
    4: [(3, 1), (5, 4), (10, 7)],
    5: [(4, 4), (6, 4), (11, 7)],
    6: [(5, 4), (12, 5)],
    7: [(1, 4), (8, 2), (13, 2)],
    8: [(7, 2), (2, 1), (9, 1), (14, 3)],
    9: [(8, 1), (3, 2), (10, 6), (15, 3)],
    10: [(9, 6), (4, 7), (11, 1), (16, 7)],
    11: [(10, 1), (5, 7), (12, 5), (17, 8)],
    12: [(11, 5), (6, 5), (18, 2)],
    13: [(7, 2), (14, 1), (19, 3)],
    14: [(13, 1), (8, 3), (15, 1), (20, 7)],
    15: [(14, 1), (9, 3), (16, 3), (21, 3)],
    16: [(15, 3), (10, 7), (17, 6), (22, 1)],
    17: [(16, 6), (11, 8), (18, 1), (23, 8)],
    18: [(17, 1), (12, 2), (24, 8)],
    19: [(13, 3), (20, 3), (25, 4)],
    20: [(19, 3), (14, 7), (21, 8), (26, 3)],
    21: [(20, 8), (15, 3), (22, 5), (27, 1)],
    22: [(21, 5), (16, 1), (23, 3), (28, 8)],
    23: [(22, 3), (17, 8), (24, 5), (29, 5)],
    24: [(23, 5), (18, 8), (30, 7)],
    25: [(19, 4), (26, 7)],
    26: [(25, 7), (20, 3), (27, 2)],
    27: [(26, 2), (21, 4), (28, 3)],
    28: [(27, 3), (22, 7), (29, 3)],
    29: [(28, 3), (23, 5), (30, 1)],
    30: [(29, 1), (24, 7)],
}

# Послідовність кроків у вигляді списків [u, v, нове_значення_для_v]:
sequence_of_steps = [
    [1, 7, 4],
    [7, 8, 6],
    [7, 13, 6],
    [1, 2, 7],
    [8, 9, 7],
    [13, 14, 7],
    [14, 15, 8],
    [9, 3, 9],
    [13, 19, 9],
    [3, 4, 10],
    [15, 16, 11],
    [15, 21, 11],
    [19, 20, 12],
    [16, 22, 12],
    [21, 27, 12],
    [9, 10, 13],
    [19, 25, 13],
    [4, 5, 14],
    [10, 11, 14],
    [27, 26, 14],
    [22, 23, 15],
    [27, 28, 15],
    [16, 17, 17],
    [5, 6, 18],
    [17, 18, 18],
    [28, 29, 18],
    [11, 12, 19],
    [29, 30, 19],
    [23, 24, 20],
]


def draw_graph_snapshot(graph_dict, current_steps, filename):
  """Малює граф: ребра зі списку послідовності зафарбовані в чорний, інші — в сірий.

  Вершини за замовчуванням мають мітку 'INF' (крім стартової 1, яка має '0'),
  а для тих вершин, до яких дійшли ребра, підставляється актуальне значення.
  """
  G = nx.Graph()
  processed_edges = set()
  for u, neighbors in graph_dict.items():
    G.add_node(u)
    for v, weight in neighbors:
      if (v, u) not in processed_edges:
        G.add_edge(u, v, weight=weight)
        processed_edges.add((v, u))

  # Розрахунок позицій (col, -row) за вашою формулою
  pos = {}
  for node in G.nodes():
    col = (node - 1) % 6
    row = (node - 1) // 6
    pos[node] = (col, -row)

  plt.figure(figsize=(10, 8))

  marked_edges = set()
  node_labels_dict = {1: "0"}  # Стартова вершина завжди 0

  for step in current_steps:
    u, v, val = step
    marked_edges.add(tuple(sorted((u, v))))
    node_labels_dict[v] = str(val)  # Оновлюємо значення другої вершини

  # Розподіл ребер на активні (чорні) та фонові (сірі)
  normal_edges = []
  active_edges = []

  for u, v in G.edges():
    curr_edge = tuple(sorted((u, v)))
    if curr_edge in marked_edges:
      active_edges.append((u, v))
    else:
      normal_edges.append((u, v))

  # Рендеринг ребер
  nx.draw_networkx_edges(
      G,
      pos,
      edgelist=normal_edges,
      width=1.5,
      edge_color="lightgray",
      alpha=0.7,
  )
  nx.draw_networkx_edges(
      G, pos, edgelist=active_edges, width=2.5, edge_color="black"
  )

  # Рендеринг вершин
  nx.draw_networkx_nodes(
      G, pos, node_size=700, node_color="skyblue", edgecolors="black"
  )

  # Формуємо підписи: якщо значення немає в словнику, ставимо 'INF'
  labels = {
      node: node_labels_dict.get(node, "INF") for node in G.nodes()
  }
  nx.draw_networkx_labels(
      G, pos, labels=labels, font_size=10, font_family="sans-serif", font_weight="bold"
  )

  # Ваги ребер червоним кольором
  edge_labels = nx.get_edge_attributes(G, "weight")
  nx.draw_networkx_edge_labels(
      G, pos, edge_labels=edge_labels, font_color="red", font_size=9
  )

  plt.axis("off")
  plt.tight_layout()
  plt.savefig(filename, dpi=200, bbox_inches="tight")
  plt.close()


if __name__ == "__main__":
  output_dir = "graph_sequence_frames"
  os.makedirs(output_dir, exist_ok=True)

  print("Початок генерації серії зображень...")

  # Генеруємо зображення для кожного префіксу від 0 до n
  for n in range(len(sequence_of_steps) + 1):
    current_subseq = sequence_of_steps[:n]
    filename = os.path.join(output_dir, f"step_{n:03d}.png")

    draw_graph_snapshot(graph, current_subseq, filename)

    if (n + 1) % 5 == 0 or n == len(sequence_of_steps):
      print(f"Оброблено кроків: {n}/{len(sequence_of_steps)}")

  print(
      f"Усі {len(sequence_of_steps) + 1} зображень успішно збережено у папці"
      f" '{output_dir}'!"
  )