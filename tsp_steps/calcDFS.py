import os
import matplotlib.pyplot as plt
import networkx as nx

# 1. Структура дерева зі зображення (батько -> [лівий_нащадок, правий_нащадок])
edges = [
    (1, 3), (1, 2),
    (3, 5), (3, 6),
    (6, 10),
    (2, 7), (2, 4),
    (7, 12), (7, 11),
    (4, 9), (4, 8)
]

# Заздалегідь обчислена послідовність обходу DFS NLR (Node -> Left -> Right)
dfs_nlr_order = [1, 3, 5, 6, 10, 2, 7, 12, 11, 4, 9, 8]

# Словник батьківських вершин для підсвічування ребра, яким ми прийшли у вузол
parent_map = {child: parent for parent, child in edges}

# 2. Створюємо граф
G = nx.Graph()
G.add_edges_from(edges)

# Фіксуємо координати вершин точно як на зображенні
pos = {
    1:  (0.0,  4.0),
    3:  (-2.2, 2.7),
    2:  (2.2,  3.1),
    5:  (-3.1, 1.4),
    6:  (-1.6, 1.5),
    10: (-1.1, 0.3),
    7:  (1.2,  1.5),
    4:  (3.3,  1.5),
    12: (0.6,  0.0),
    11: (2.0, -0.1),
    9:  (2.8,  0.1),
    8:  (4.0,  0.2),
}

# Папка для збереження зображень
output_dir = "dfs_nlr_steps"
os.makedirs(output_dir, exist_ok=True)

# Списки для накопичення стану
visited_nodes = []
visited_edges = []

# 3. Генерація зображень (step = 0 — початковий стан, 1..12 — кроки обходу)
for step in range(len(dfs_nlr_order) + 1):
    fig, ax = plt.subplots(figsize=(9, 6))

    if step > 0:
        curr_node = dfs_nlr_order[step - 1]
        visited_nodes.append(curr_node)
        if curr_node in parent_map:
            visited_edges.append((parent_map[curr_node], curr_node))

    # Малюємо всі ребра дерева світло-сірим кольором
    nx.draw_networkx_edges(
        G, pos, ax=ax,
        edge_color="#CBD5E1",
        width=2.5
    )

    # Малюємо вже пройдені ребра поверх сірих із накопиченням
    if visited_edges:
        prev_edges = visited_edges[:-1]
        curr_edge = [visited_edges[-1]]

        if prev_edges:
            nx.draw_networkx_edges(
                G, pos, ax=ax,
                edgelist=prev_edges,
                edge_color="#2563EB",
                width=3.2,
                arrows=True,
                arrowstyle="-|>",
                arrowsize=18,
                node_size=950
            )

        nx.draw_networkx_edges(
            G, pos, ax=ax,
            edgelist=curr_edge,
            edge_color="#DC2626",
            width=3.8,
            arrows=True,
            arrowstyle="-|>",
            arrowsize=20,
            node_size=950
        )

    # Кольори вершин: поточна — червона, вже відвідані — сині, невідвідані — сірі
    active_node = visited_nodes[-1] if visited_nodes else None
    node_colors = []
    for node in G.nodes():
        if node == active_node:
            node_colors.append("#DC2626")
        elif node in visited_nodes:
            node_colors.append("#2563EB")
        else:
            node_colors.append("#64748B")

    nx.draw_networkx_nodes(
        G, pos, ax=ax,
        node_color=node_colors,
        node_size=950,
        edgecolors="white",
        linewidths=2
    )
    nx.draw_networkx_labels(
        G, pos, ax=ax,
        font_color="white",
        font_size=12,
        font_weight="bold"
    )

    # Заголовок із поточним станом обходу
    if step == 0:
        title = "Крок 0: Початковий граф (DFS NLR: Node → Left → Right)"
    else:
        path_str = " → ".join(map(str, visited_nodes))
        title = f"Крок {step} (відвідано вершину {active_node}):\n{path_str}"

    ax.set_title(title, fontsize=12, fontweight="bold", pad=12)
    ax.set_xlim(-4.0, 4.8)
    ax.set_ylim(-0.8, 4.7)
    ax.axis("off")
    plt.tight_layout()

    filename = os.path.join(output_dir, f"step_{step:02d}.png")
    plt.savefig(filename, dpi=150)
    plt.close(fig)

print(f"Готово! Збережено {len(dfs_nlr_order) + 1} зображень у папку '{output_dir}/'.")