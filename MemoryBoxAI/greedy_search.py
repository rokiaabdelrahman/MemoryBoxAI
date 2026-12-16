
import heapq
from heuristic import heuristic


def greedy_search(graph, start, goal):

    priority_queue = []

    heapq.heappush(
        priority_queue,
        (heuristic(start, goal), [start])
    )

    visited = set()
    nodes_visited = 0

    while priority_queue:

        current_heuristic, path = heapq.heappop(priority_queue)

        current_node = path[-1]

        if current_node in visited:
            continue

        visited.add(current_node)
        nodes_visited += 1

        if current_node == goal:

            path_cost = 0

            for i in range(len(path) - 1):

                for neighbor, cost in graph[path[i]]:

                    if neighbor == path[i + 1]:
                        path_cost += cost
                        break

            return path, path_cost, nodes_visited

        for neighbor, cost in graph[current_node]:

            if neighbor not in visited:

                new_path = path + [neighbor]

                new_heuristic = heuristic(neighbor, goal)

                heapq.heappush(
                    priority_queue,
                    (new_heuristic, new_path)
                )

    return None, float("inf"), nodes_visited


if __name__ == "__main__":

    from graph_builder import memories, graph

    start = 1
    goal = 4

    path, path_cost, nodes_visited = greedy_search(
        graph, start, goal
    )

    if path:

        print("Greedy Search Result:")

        for memory_id in path:
            print(memories[memory_id])

        print("Path Cost:", path_cost)
        print("Nodes Visited:", nodes_visited)

    else:
        print("No Path Found!")
