from graph import generate_graph
from aco import AntColony
from astar_test import astar_path
from dijkstra_test import dijkstra_path
from experiments import (
    run_aco_experiments,
    run_single_algorithms,
    path_length
)
from visualization import (
    draw_graph_with_paths,
    plot_aco_convergence
)


def main():
    print("=== Генерація графа ===")
    graph = generate_graph(num_nodes=300, k_neighbors=6)
    start, end = 0, 299

    print("\n=== Запуск детермінованих алгоритмів ===")
    base_results = run_single_algorithms(graph, start, end)

    print("A* алгоритм:")
    print(f"  Довжина шляху: {base_results['astar_len']:.2f}")
    print(f"  Час виконання: {base_results['astar_time']:.4f} сек\n")

    print("Алгоритм Дейкстри:")
    print(f"  Довжина шляху: {base_results['dijkstra_len']:.2f}")
    print(f"  Час виконання: {base_results['dijkstra_time']:.4f} сек\n")

    print("=== Статистичний аналіз ACO ===")
    aco_stats = run_aco_experiments(graph, start, end, runs=20)

    print("Мурашиний алгоритм (ACO):")
    print(f"  Середня довжина шляху: {aco_stats['mean_length']:.2f}")
    print(f"  Стандартне відхилення: {aco_stats['std_length']:.2f}")
    print(f"  Середній час виконання: {aco_stats['mean_time']:.4f} сек")
    print(f"  σ часу: {aco_stats['std_time']:.4f} сек\n")

    print("=== Запуск ACO для візуалізації ===")
    colony = AntColony(graph)
    aco_path, aco_length = colony.find_path(start, end)

    print(f"Найкраща довжина ACO (один запуск): {aco_length:.2f}")

    print("\n=== Візуалізація результатів ===")
    astar = astar_path(graph, start, end)

    draw_graph_with_paths(
        graph=graph,
        astar_path=astar,
        aco_path=aco_path,
        start=start,
        end=end
    )

    plot_aco_convergence(colony.best_lengths)

    print("\n✔ Візуалізацію завершено. Програма виконана успішно.")


if __name__ == "__main__":
    main()
