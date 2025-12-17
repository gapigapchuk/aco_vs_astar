import random


class AntColony:
    def __init__(
        self,
        graph,
        n_ants=30,
        n_iterations=50,
        alpha=1.0,
        beta=2.0,
        evaporation=0.5,
        Q=100
    ):
        self.graph = graph
        self.n_ants = n_ants
        self.n_iterations = n_iterations
        self.alpha = alpha
        self.beta = beta
        self.evaporation = evaporation
        self.Q = Q

        self.pheromone = {}
        self.best_lengths = []

        for u, v in graph.edges:
            self.pheromone[(u, v)] = 1.0
            self.pheromone[(v, u)] = 1.0

    def _probability(self, u, v):
        pher = self.pheromone[(u, v)] ** self.alpha
        dist = self.graph[u][v]["weight"]
        return pher * (1 / dist) ** self.beta

    def _path_length(self, path):
        return sum(
            self.graph[path[i]][path[i + 1]]["weight"]
            for i in range(len(path) - 1)
        )

    def find_path(self, start, end):
        best_path = None
        best_length = float("inf")

        for _ in range(self.n_iterations):
            all_paths = []

            for _ in range(self.n_ants):
                current = start
                visited = {current}
                path = [current]

                while current != end:
                    neighbors = [
                        v for v in self.graph.neighbors(current)
                        if v not in visited
                    ]
                    if not neighbors:
                        break

                    probs = [self._probability(current, v) for v in neighbors]
                    total = sum(probs)
                    probs = [p / total for p in probs]

                    next_node = random.choices(neighbors, probs)[0]

                    # локальне оновлення феромону (ACS)
                    self.pheromone[(current, next_node)] *= 0.9

                    path.append(next_node)
                    visited.add(next_node)
                    current = next_node

                if current == end:
                    length = self._path_length(path)
                    all_paths.append((path, length))

                    if length < best_length:
                        best_length = length
                        best_path = path

            for edge in self.pheromone:
                self.pheromone[edge] *= (1 - self.evaporation)

            for path, length in all_paths:
                for i in range(len(path) - 1):
                    edge = (path[i], path[i + 1])
                    self.pheromone[edge] += self.Q / length

            self.best_lengths.append(best_length)

        return best_path, best_length
