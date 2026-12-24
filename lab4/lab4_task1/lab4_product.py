import matplotlib.pyplot as plt
import matplotlib.patches as patches

edges1 = [("v1", "v3"), ("v1", "v7"), ("v2", "v3"), ("v2", "v4"), ("v3", "v4"), ("v3", "v5"), ("v4", "v7")]
edges2 = [("v1", "v4"), ("v2", "v4"), ("v2", "v7"), ("v3", "v4"), ("v3", "v6"), ("v6", "v7")]

nodes1 = sorted(list(set(n for edge in edges1 for n in edge)))  # Граф 1 (горизонтальна вісь)
nodes2 = sorted(list(set(n for edge in edges2 for n in edge)))  # Граф 2 (вертикальна вісь)

x_coords = {node: i for i, node in enumerate(nodes1)}
y_coords = {node: i for i, node in enumerate(nodes2)}

fig, ax = plt.subplots(figsize=(10, 10))

for v in nodes2:
    y = y_coords[v]
    for u in nodes1:
        x = x_coords[u]
        ax.scatter(x, y, color='indigo', s=180, zorder=5)

        ax.text(x + 0.12, y + 0.12, f"({u},{v})", fontsize=9, color='black', alpha=0.8)

for v in nodes2:
    y = y_coords[v]
    for u1, u2 in edges1:
        x1, x2 = x_coords[u1], x_coords[u2]

        arc = patches.FancyArrowPatch(
            (x1, y), (x2, y),
            connectionstyle="arc3,rad=0.2",
            color="cornflowerblue",
        )
        ax.add_patch(arc)

for u in nodes1:
    x = x_coords[u]
    for v1, v2 in edges2:
        y1, y2 = y_coords[v1], y_coords[v2]

        arc = patches.FancyArrowPatch(
            (x, y1), (x, y2),
            connectionstyle="arc3,rad=-0.2",
            color="salmon",
        )
        ax.add_patch(arc)

ax.set_xlim(-0.5, len(nodes1) - 0.5)
ax.set_ylim(-0.5, len(nodes2) - 0.5)

ax.axis("off")
fig.tight_layout()
fig.savefig("graph_product.png", dpi=300, bbox_inches='tight')
plt.close(fig)