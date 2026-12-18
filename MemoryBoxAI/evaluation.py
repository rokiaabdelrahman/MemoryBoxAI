
import time

from search_engine import ALGORITHMS


# ==============================
# Run One Algorithm
# ==============================

def run_algorithm(algorithm, graph, start, goal):

    start_time = time.perf_counter()

    result = algorithm(graph, start, goal)

    end_time = time.perf_counter()

    execution_time = end_time - start_time

    return result, execution_time


# ==============================
# Compare All Algorithms
# ==============================

def compare_algorithms(graph, start, goal):

    if start not in graph or goal not in graph:
        raise ValueError("Start or Goal Memory does not exist.")

    results = {}

    for name, algorithm in ALGORITHMS.items():

        result, execution_time = run_algorithm(
            algorithm,
            graph,
            start,
            goal
        )

        path, path_cost, nodes_visited = result

        results[name] = {
            "Path": path,
            "Path Cost": path_cost,
            "Nodes Visited": nodes_visited,
            "Execution Time": execution_time
        }

    return results


# ==============================
# Display Results
# ==============================

def display_results(results):

    for name, result in results.items():

        print("\n----------------------")
        print(name)
        print("----------------------")

        print("Path:", result["Path"])
        print("Path Cost:", result["Path Cost"])
        print("Nodes Visited:", result["Nodes Visited"])
        print("Execution Time:", result["Execution Time"], "seconds")


# ==============================
# Run Evaluation Directly
# ==============================

if __name__ == "__main__":

    from graph_builder import get_memories, get_connections, build_graph

    memories = get_memories()
    connections = get_connections()
    graph = build_graph(memories, connections)

    start = 1
    goal = 4

    results = compare_algorithms(graph, start, goal)

    display_results(results)

