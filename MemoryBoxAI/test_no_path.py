from search_algorithms import bfs, dfs
from cost_search import ucs

graph = {
    "A": [("B", 2)],
    "B": [("A", 2)],
    "C": [("D", 1)],
    "D": [("C", 1)]
}

start = "A"
goal = "D"

print("--- BFS ---")
print(bfs(graph, start, goal))

print("--- DFS ---")
print(dfs(graph, start, goal))

print("--- UCS ---")
print(ucs(graph, start, goal))