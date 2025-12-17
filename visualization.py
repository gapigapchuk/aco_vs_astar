import matplotlib.pyplot as plt
import networkx as nx


def draw_graph_with_paths(graph, astar_path, aco_path, start, end):
    pos = nx.get_node_attributes(graph, "pos")

    plt.figure(figsize=(10, 10))
    nx.draw(
        graph,
        pos,
        node_size=20,
        node_color="lightgray",
        edge_color="gray",
        alpha=0.6
    )

    # шлях A*
    if astar_path:
        edges_astar = list(zip(astar_path, astar_path[1:]))
        nx.draw_networkx_edges(
            graph, pos,
            edgelist=edges_astar,
            edge_color="red",
            width=2,
            label="A*"
        )

    # шлях ACO
    if aco_path:
        edges_aco = list(zip(aco_path, aco_path[1:]))
        nx.draw_networkx_edges(
            graph, pos,
            edgelist=edges_aco,
            edge_color="green",
            width=2,
            label="ACO"
        )

    # старт і фініш
    nx.draw_networkx_nodes(
        graph, pos,
        nodelist=[start],
        node_color="blue",
        node_size=100,
        label="Start"
    )

    nx.draw_networkx_nodes(
        graph, pos,
        nodelist=[end],
        node_color="orange",
        node_size=100,
        label="End"
    )

    plt.title("Граф і знайдені маршрути")
    plt.legend()
    plt.show()


def plot_aco_convergence(best_lengths):
    plt.figure(figsize=(8, 5))
    plt.plot(best_lengths)
    plt.xlabel("Ітерація")
    plt.ylabel("Довжина найкращого шляху")
    plt.title("Конвергенція мурашиного алгоритму (ACO)")
    plt.grid(True)
    plt.show()



