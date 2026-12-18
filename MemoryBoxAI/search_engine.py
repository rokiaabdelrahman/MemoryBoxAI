
import time

from search_algorithms import bfs, dfs
from cost_search import ucs
from greedy_search import greedy_search
from A_star import a_star


# ==============================
# Available Search Algorithms
# ==============================

ALGORITHMS = {
    "BFS": bfs,
    "DFS": dfs,
    "UCS": ucs,
    "Greedy": greedy_search,
    "A*": a_star
}


# ==============================
# Search Memory
# ==============================

def search_memory(graph, start, goal, algorithm_name):

    if algorithm_name not in ALGORITHMS:
        raise ValueError("Invalid Search Algorithm")

    if start not in graph or goal not in graph:
        raise ValueError("Start or Goal Memory does not exist")

    algorithm = ALGORITHMS[algorithm_name]

    start_time = time.perf_counter()

    path, path_cost, nodes_visited = algorithm(
        graph, start, goal
    )

    end_time = time.perf_counter()

    execution_time = end_time - start_time

    return {
        "Algorithm": algorithm_name,
        "Path": path,
        "Path Cost": path_cost,
        "Nodes Visited": nodes_visited,
        "Execution Time": execution_time,
        "Found": path is not None
    }


# ==============================
# Run Search Engine Directly
# ==============================

if __name__ == "__main__":

    from graph_builder import (
        get_memories,
        get_connections,
        build_graph
    )

    memories = get_memories()
    connections = get_connections()

    graph = build_graph(memories, connections)

    start = 1
    goal = 4

    result = search_memory(
        graph,
        start,
        goal,
        "BFS"
    )

    print("\nSearch Engine Result")
    print("--------------------")

    print("Algorithm:", result["Algorithm"])
    print("Found:", result["Found"])
    print("Path:", result["Path"])
    print("Path Cost:", result["Path Cost"])
    print("Nodes Visited:", result["Nodes Visited"])
    print("Execution Time:", result["Execution Time"], "seconds")

    if result["Path"]:

        print("\nMemory Path:")

        for memory_id in result["Path"]:
            print(memories[memory_id])

    else:
        print("No Path Found!")

