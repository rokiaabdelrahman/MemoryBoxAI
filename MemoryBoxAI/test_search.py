
from graph_builder import memories, graph

from search_algorithms import bfs, dfs
from cost_search import ucs
from greedy_search import greedy_search
from A_star import a_star

# Initial State and Goal State
start = 1  # AI Lecture
goal = 3   # Birthday

print("========== MemoryBoxAI Testing ==========")

print("Initial State:", memories[start])
print("Goal State:", memories[goal])

# BFS Testing
print("\n----- BFS -----")

path, cost, nodes = bfs(graph, start, goal)

print("Path:", [memories[i] for i in path] if path else None)
print("Cost:", cost)
print("Nodes Visited:", nodes)

# DFS Testing
print("\n----- DFS -----")

path, cost, nodes = dfs(graph, start, goal)

print("Path:", [memories[i] for i in path] if path else None)
print("Cost:", cost)
print("Nodes Visited:", nodes)

# UCS Testing
print("\n----- UCS -----")

path, cost, nodes = ucs(graph, start, goal)

print("Path:", [memories[i] for i in path] if path else None)
print("Cost:", cost)
print("Nodes Visited:", nodes)

# Greedy Testing
print("\n----- Greedy Search -----")

path, cost, nodes = greedy_search(graph, start, goal)

print("Path:", [memories[i] for i in path] if path else None)
print("Cost:", cost)
print("Nodes Visited:", nodes)

# A* Testing
print("\n----- A* -----")

path, cost, nodes = a_star(graph, start, goal)

print("Path:", [memories[i] for i in path] if path else None)
print("Cost:", cost)
print("Nodes Visited:", nodes)