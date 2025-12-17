import math
import networkx as nx


def heuristic(u, v, graph):
    x1, y1 = graph.nodes[u]["pos"]
    x2, y2 = graph.nodes[v]["pos"]
    return math.hypot(x2 - x1, y2 - y1)


def astar_path(graph, start, end):
    return nx.astar_path(
        graph,
        start,
        end,
        heuristic=lambda u, v: heuristic(u, v, graph),
        weight="weight"
    )
