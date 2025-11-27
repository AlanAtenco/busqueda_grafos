from collections import deque

graph = {
    "Router": ["Switch", "PC1"],
    "Switch": ["Servidor A", "Servidor B"],
    "PC1": [],
    "Servidor A": [],
    "Servidor B": []
}

# BFS
def bfs(graph, start):
    visited = []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.append(node)
            queue.extend([n for n in graph[node] if n not in visited])
    return visited

# DFS
def dfs(graph, start, visited=None):
    if visited is None:
        visited = []
    visited.append(start)
    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)
    return visited

print("BFS:", bfs(graph, "Router"))
print("DFS:", dfs(graph, "Router"))
