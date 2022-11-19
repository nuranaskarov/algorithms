# Algorithm: Depth-First Search
# Complexity: Θ(V + E)
# Author: Nuran Askarov


def dfs(graph, start):
    visited = set()
    stack = [start]
    path = []

    while stack:
        node = stack.pop()
        
        if node not in visited:
            visited.add(node)
            path.append(node)
            
            neighbors = graph.get(node, [])
            stack.extend(neighbors)

    return path
