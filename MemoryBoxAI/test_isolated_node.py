from search_algorithms import bfs, dfs
from cost_search import ucs

graph = {
    "A": [("B", 2)],
    "B": [("A", 2)],
    "C": []
}

start = "A"
goal = "C"

print("--- BFS ---")
print(bfs(graph, start, goal))

print("--- DFS ---")
print(dfs(graph, start, goal))

print("--- UCS ---")
print(ucs(graph, start, goal))