# Algorithm: Breadth-First Search
# Complexity: Θ(V + E)
# Author: Nuran Askarov


from collections import deque


def bfs(graph, start):
    visited = set([start])
    queue = deque([start])
    path = []

    while queue:
        node = queue.popleft()
        path.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return path
