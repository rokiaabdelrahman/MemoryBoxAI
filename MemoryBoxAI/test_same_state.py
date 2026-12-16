from search_algorithms import bfs, dfs
from cost_search import ucs

graph = {
    "A": [("B", 2)],
    "B": [("A", 2)]
}

start = "A"
goal = "A"

if start == goal:
    print("The requested memory is already the current memory.")
else:
    print("Running Search Algorithms...")

    print("BFS:", bfs(graph, start, goal))
    print("DFS:", dfs(graph, start, goal))
    print("UCS:", ucs(graph, start, goal))