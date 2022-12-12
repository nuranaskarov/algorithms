# Algorithm: Bellman-Ford
# Complexity: Θ(V * E)
# Author: Nuran Askarov


def bellman_ford(graph, start):
    shortest_paths = { node: float("inf") for node in graph }
    shortest_paths[start] = 0

    for _ in range(len(graph) - 1):
        for node in graph:
            for neighbor, weight in graph.get(node, []):
                tentative_distance = shortest_paths[node] + weight
                if tentative_distance < shortest_paths[neighbor]:
                    shortest_paths[neighbor] = tentative_distance

    for node in graph:
        for neighbor, weight in graph.get(node, []):
            tentative_distance = shortest_paths[node] + weight
            if tentative_distance < shortest_paths[neighbor]:
                raise ValueError("Graph contains a negative weight cycle")

    return shortest_paths
