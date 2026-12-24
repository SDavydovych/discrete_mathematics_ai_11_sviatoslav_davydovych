import os
import matplotlib.pyplot as plt
import networkx as nx

# 1. Матриця суміжності 8x8 із завдання (індексація 1..8)
INF = float('inf')
adj_matrix = [
    [INF, 5,   5,   5,   4,   6,   5,   5],
    [5,   INF, 7,   3,   3,   5,   4,   5],
    [5,   7,   INF, 4,   5,   6,   4,   5],
    [5,   3,   4,   INF, 1,   2,   5,   1],
    [4,   3,   5,   1,   INF, 5,   1,   1],
    [6,   5,   6,   2,   5,   INF, 2,   3],
    [5,   4,   4,   5,   1,   2,   INF, 5],
    [5,   5,   5,   1,   1,   3,   5,   INF],
]

# 2. Штучно задана послідовність обходу, обчислена раніше
tour = [1, 5, 4, 8, 6, 7, 2, 3, 1]

# 3. Створюємо повний неорієнтований граф для фону
G = nx.Graph()
num_nodes = len(adj_matrix)

for i in range(num_nodes):
    G.add_node(i + 1)

for i in range(num_nodes):
    for j in range(i + 1, num_nodes):
        weight = adj_matrix[i][j]
        if weight != INF:
            G.add_edge(i + 1, j + 1, weight=weight)

# Фіксуємо координати вершин, щоб граф не "стрибав" між кадрами
pos = nx.circular_layout(G)

# Папка для збереження зображень
output_dir = "tsp_steps"
os.makedirs(output_dir, exist_ok=True)

# Списки для накопичення стану пройденого маршруту
visited_edges = []
visited_edge_labels = {}
visited_nodes = {tour[0]}
total_distance = 0

# 4. Генерація зображень (step = 0 — початковий стан, 1..8 — кроки обходу)
for step in range(len(tour)):
    fig, ax = plt.subplots(figsize=(8, 8))

    if step > 0:
        u = tour[step - 1]
        v = tour[step]
        w = adj_matrix[u - 1][v - 1]
        
        visited_edges.append((u, v))
        # Зберігаємо підпис ваги тільки для проведеного ребра
        visited_edge_labels[(u, v)] = str(w)
        visited_nodes.add(v)
        total_distance += w

    # Малюємо всі ребра повного графа сірим кольором (без підписів ваг)
    nx.draw_networkx_edges(
        G, pos, ax=ax,
        edge_color="#D3D3D3",
        width=1.2,
        style="solid"
    )

    # Малюємо вже пройдені ребра поверх сірих (із напрямком стрілки)
    if visited_edges:
        # Попередні ребра — сині, останній доданий крок — червоний
        prev_edges = visited_edges[:-1]
        curr_edge = [visited_edges[-1]]

        if prev_edges:
            nx.draw_networkx_edges(
                G, pos, ax=ax,
                edgelist=prev_edges,
                edge_color="#2563EB",
                width=2.8,
                arrows=True,
                arrowstyle="-|>",
                arrowsize=18,
                node_size=900
            )

        nx.draw_networkx_edges(
            G, pos, ax=ax,
            edgelist=curr_edge,
            edge_color="#DC2626",
            width=3.5,
            arrows=True,
            arrowstyle="-|>",
            arrowsize=20,
            node_size=900
        )

        # Підписуємо ваги лише біля проведених ребер
        nx.draw_networkx_edge_labels(
            G, pos, ax=ax,
            edge_labels=visited_edge_labels,
            font_size=11,
            font_weight="bold",
            font_color="#111827",
            label_pos=0.45,
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.85)
        )

    # Кольори вершин: поточна активна — червона, відвідані — сині, решта — сірі
    current_node = tour[step]
    node_colors = []
    for node in G.nodes():
        if node == current_node:
            node_colors.append("#DC2626")
        elif node in visited_nodes:
            node_colors.append("#2563EB")
        else:
            node_colors.append("#9CA3AF")

    nx.draw_networkx_nodes(
        G, pos, ax=ax,
        node_color=node_colors,
        node_size=900,
        edgecolors="white",
        linewidths=2
    )
    nx.draw_networkx_labels(
        G, pos, ax=ax,
        font_color="white",
        font_size=13,
        font_weight="bold"
    )

    # Заголовок із поточним маршрутом та довжиною
    if step == 0:
        title = f"Крок 0: Повний граф (старт у вершині {tour[0]})"
    else:
        path_str = " → ".join(map(str, tour[:step + 1]))
        title = f"Крок {step}: {path_str}\nПоточна довжина: {total_distance}"

    ax.set_title(title, fontsize=13, fontweight="bold", pad=15)
    ax.axis("off")
    plt.tight_layout()

    filename = os.path.join(output_dir, f"step_{step:02d}.png")
    plt.savefig(filename, dpi=150)
    plt.close(fig)

print(f"Готово! Збережено {len(tour)} зображень у папку '{output_dir}/'.")