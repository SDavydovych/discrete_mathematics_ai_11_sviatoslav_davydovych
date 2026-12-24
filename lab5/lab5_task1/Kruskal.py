import heapq

INF = 5000
# список суміжності з вагою ребер
G = {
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
    30: [(29, 1), (24, 7)]
}

def dijekstra(graph: dict, start) -> list:
    weights = {v: INF for v in graph}
    visited = {v : False for v in graph}
    weights[start] = 0

    pq = [(0, start, start, 0)]

    while pq:
        current_weight, current_vertex, j, we = heapq.heappop(pq)

        if visited[current_vertex]:
            continue

        print(f"({j},{current_vertex}, {we})")

        visited[current_vertex] = True

        for n, w in graph[current_vertex]:
            if visited[n]:
                continue

            dist = current_weight+w
            if dist < weights[n]:
                weights[n] = dist
                heapq.heappush(pq, (dist, n, current_vertex, weights[n]))
            
    return weights

distances = dijekstra(G, 1)