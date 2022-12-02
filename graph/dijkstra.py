# Algorithm: Dijkstra
# Complexity: Θ((V + E) log V)
# Author: Nuran Askarov


import heapq


def dijkstra(graph, start):
    shortest_paths = { node: float("inf") for node in graph }
    shortest_paths[start] = 0

    heap = [(0, start)]

    while heap:
        distance, node = heapq.heappop(heap)

        if distance > shortest_paths[node]:
            continue

        for neighbor, weight in graph.get(node, []):
            tentative_distance = distance + weight

            if tentative_distance >= shortest_paths[neighbor]:
                continue

            shortest_paths[neighbor] = tentative_distance
            heapq.heappush(heap, (tentative_distance, neighbor))

    return shortest_paths
            
