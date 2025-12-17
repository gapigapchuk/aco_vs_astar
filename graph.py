import random
import math
import networkx as nx


def generate_graph(num_nodes=200, k_neighbors=5, seed=42):
    random.seed(seed)
    G = nx.Graph()

    positions = {
        i: (random.uniform(0, 1000), random.uniform(0, 1000))
        for i in range(num_nodes)
    }

    for node, pos in positions.items():
        G.add_node(node, pos=pos)

    for i in G.nodes:
        x1, y1 = positions[i]
        distances = []

        for j in G.nodes:
            if i == j:
                continue
            x2, y2 = positions[j]
            dist = math.hypot(x2 - x1, y2 - y1)
            distances.append((dist, j))

        distances.sort()
        for dist, j in distances[:k_neighbors]:
            G.add_edge(i, j, weight=dist)

    return G
