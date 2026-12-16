from search_algorithms import bfs, dfs
from cost_search import ucs

graph = {}

start = "A"
goal = "D"

print("--- BFS ---")
print(bfs(graph, start, goal))

print("--- DFS ---")
print(dfs(graph, start, goal))

print("--- UCS ---")
print(ucs(graph, start, goal))