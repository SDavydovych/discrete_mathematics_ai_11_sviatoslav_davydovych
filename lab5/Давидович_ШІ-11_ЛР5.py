""" Дейкстра через чергу пріоритетів """
import heapq

INF = 5000

G = graph = {
    1:  [(2, 7), (7, 4)],
    2:  [(1, 7), (3, 5), (8, 3)],
    3:  [(2, 5), (4, 3), (9, 3)],
    4:  [(3, 3), (5, 8), (10, 4)],
    5:  [(4, 8), (6, 6), (11, 4)],
    6:  [(5, 6), (12, 1)],

    7:  [(8, 2), (1, 4), (13, 7)],
    8:  [(7, 2), (9, 7), (2, 3), (14, 1)],
    9:  [(8, 7), (10, 1), (3, 3), (15, 7)],
    10: [(9, 1), (11, 2), (4, 4), (16, 4)],
    11: [(10, 2), (12, 8), (5, 4), (17, 1)],
    12: [(11, 8), (6, 1), (18, 3)],

    13: [(14, 2), (7, 7), (19, 7)],
    14: [(13, 2), (15, 5), (8, 1), (20, 1)],
    15: [(14, 5), (16, 2), (9, 7), (21, 6)],
    16: [(15, 2), (17, 7), (10, 4), (22, 7)],
    17: [(16, 7), (18, 7), (11, 1), (23, 4)],
    18: [(17, 7), (12, 3), (24, 5)],

    19: [(20, 1), (13, 7), (25, 2)],
    20: [(19, 1), (21, 3), (14, 1), (26, 2)],
    21: [(20, 3), (22, 1), (15, 6), (27, 1)],
    22: [(21, 1), (23, 1), (16, 7), (28, 8)],
    23: [(22, 1), (24, 5), (17, 4), (29, 3)],
    24: [(23, 5), (18, 5), (30, 8)],

    25: [(26, 3), (19, 2)],
    26: [(25, 3), (27, 3), (20, 2)],
    27: [(26, 3), (28, 3), (21, 1)],
    28: [(27, 3), (29, 3), (22, 8)],
    29: [(28, 3), (30, 1), (23, 3)],
    30: [(29, 1), (24, 8)]
}
def find_distances(graph: dict, start) -> list:
    print("\n\nПослідовно проведені ребра:")
    weights = {v: INF for v in graph}
    visited = {v : False for v in graph}
    weights[start] = 0

    parents = {v : v for v in graph}
    pq = [(0, start, start)]

    while pq:
        current_weight, current_vertex, prev = heapq.heappop(pq)

        if visited[current_vertex]:
            continue

        if current_weight>0:
            print(f"Проведено ребро ({prev}->{current_vertex})")
            parents[current_vertex] = prev

        visited[current_vertex] = True

        for n, w in graph[current_vertex]:
            if visited[n]:
                continue

            dist = current_weight+w
            if dist < weights[n]:
                weights[n] = dist
                heapq.heappush(pq, (dist, n, current_vertex))
            
    return weights, parents

distances, parents = find_distances(G, 1)
print("\nВершини пронумеровані послідовно зліва-направо зверху-вниз")
print("Модуль відстані до кожної вершини: ")
for v in distances:
    print(f"Відстань до вершини {v} = {distances[v]}")

sequence = []
current = 30
while current!=1:
    sequence.insert(0, current)
    current=parents[current]

print("\nНайкоротший шлях від т.1 до т.30")
print("1->", end="")
for v in sequence[:-1]:
    print(f"{v}->", end="")
print("30")