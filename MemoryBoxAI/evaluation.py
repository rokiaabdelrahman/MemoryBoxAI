import time

from search_algorithms import bfs, dfs
from cost_search import ucs
from greedy_search import greedy_search
from A_star import a_star
def run_algorithm(algorithm, graph, start, goal):

    start_time = time.perf_counter()

    result = algorithm(graph, start, goal)

    end_time = time.perf_counter()

    execution_time = end_time - start_time

    return result, execution_time
def compare_algorithms(graph, start, goal):

    algorithms = {
        "BFS": bfs,
        "DFS": dfs,
        "UCS": ucs,
        "Greedy": greedy_search,
        "A*": a_star
    }

    results = {}

    for name, algorithm in algorithms.items():

        result, execution_time = run_algorithm(
            algorithm, graph, start, goal
        )

        path, path_cost, nodes_visited = result
            
        results[name] = {
            "Path": path,
            "Path Cost": path_cost,
            "Nodes Visited": nodes_visited,
            "Execution Time": execution_time
        }

    return results

def display_results(results):

    for name, result in results.items():

        print("\n----------------------")
        print(name)
        print("----------------------")

        print("Path:", result["Path"])
        print("Path Cost:", result["Path Cost"])
        print("Nodes Visited:", result["Nodes Visited"])
        print("Execution Time:", result["Execution Time"], "seconds")





if __name__ == "__main__":

    from graph_builder import graph, memories

    start = 1
    goal = 4

    results = compare_algorithms(graph, start, goal)

    display_results(results)