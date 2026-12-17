
from graph_builder import graph, memories

from search_algorithms import bfs, dfs
from cost_search import ucs
from greedy_search import greedy_search
from A_star import a_star


# Available Search Algorithms

ALGORITHMS = {
    "BFS": bfs,
    "DFS": dfs,
    "UCS": ucs,
    "Greedy": greedy_search,
    "A*": a_star
}
