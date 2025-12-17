import networkx as nx


def dijkstra_path(graph, start, end):
    return nx.dijkstra_path(graph, start, end, weight="weight")
