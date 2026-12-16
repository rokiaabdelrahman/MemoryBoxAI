
from search_algorithms import bfs, dfs
from cost_search import ucs


# Temporary Test Graph
graph = {
    "A": [("B", 2), ("C", 1)],
    "B": [("A", 2), ("D", 2)],
    "C": [("A", 1), ("D", 1)],
    "D": [("B", 2), ("C", 1)]
}

start = "A"
goal = "D"


# BFS
print("\n--- BFS ---")
print(bfs(graph, start, goal))


# DFS
print("\n--- DFS ---")
print(dfs(graph, start, goal))


# UCS
print("\n--- UCS ---")
print(ucs(graph, start, goal))
