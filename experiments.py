import time
import statistics
from aco import AntColony
from astar_test import astar_path
from dijkstra_test import dijkstra_path


def path_length(graph, path):
    return sum(
        graph[path[i]][path[i + 1]]["weight"]
        for i in range(len(path) - 1)
    )


def run_aco_experiments(graph, start, end, runs=20):
    lengths = []
    times = []

    for _ in range(runs):
        colony = AntColony(graph)
        t0 = time.perf_counter()
        _, length = colony.find_path(start, end)
        t1 = time.perf_counter()

        lengths.append(length)
        times.append(t1 - t0)

    return {
        "mean_length": statistics.mean(lengths),
        "std_length": statistics.stdev(lengths),
        "mean_time": statistics.mean(times),
        "std_time": statistics.stdev(times)
    }


def run_single_algorithms(graph, start, end):
    t0 = time.perf_counter()
    a_star = astar_path(graph, start, end)
    t1 = time.perf_counter()

    t2 = time.perf_counter()
    dijkstra = dijkstra_path(graph, start, end)
    t3 = time.perf_counter()

    return {
        "astar_len": path_length(graph, a_star),
        "astar_time": t1 - t0,
        "dijkstra_len": path_length(graph, dijkstra),
        "dijkstra_time": t3 - t2
    }
