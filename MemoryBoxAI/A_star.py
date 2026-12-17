
## A*

import heapq
from heuristic import heuristic


def a_star(graph, start, goal):

    priority_queue = []

    heapq.heappush(
        priority_queue,
        (heuristic(start, goal), 0, [start])
    )

    best_cost = {start: 0}
    expanded_cost = {}

    nodes_visited = 0

    while priority_queue:

        estimated_total, current_cost, path = heapq.heappop(
            priority_queue
        )

        current_node = path[-1]

        # Ignore outdated paths
        if current_cost > best_cost.get(
            current_node, float("inf")
        ):
            continue

        if current_cost >= expanded_cost.get(
            current_node, float("inf")
        ):
            continue

        expanded_cost[current_node] = current_cost
        nodes_visited += 1
        if current_node == goal:
            return path, current_cost, nodes_visited

        # Explore neighbors
        for neighbor, cost in graph[current_node]:

            new_cost = current_cost + cost

            if new_cost < best_cost.get(
                neighbor, float("inf")
            ):

                best_cost[neighbor] = new_cost

                new_path = path + [neighbor]

                estimated_cost = (
                    new_cost + heuristic(neighbor, goal)
                )

                heapq.heappush(
                    priority_queue,
                    (estimated_cost, new_cost, new_path)
                )

    return None, float("inf"), nodes_visited
<<<<<<< HEAD


if __name__ == "__main__":

    from graph_builder import memories, graph

    start = 1
    goal = 4

    path, total_cost, nodes_visited = a_star(
        graph, start, goal
    )

    if path:

        print("A* Search Result:")

        for memory_id in path:
            print(memories[memory_id])

        print("Total Cost:", total_cost)
        print("Nodes Visited:", nodes_visited)

    else:
        print("No Path Found!")
=======
>>>>>>> 7c3020550f1f9f55e76da0aba1fc11ff59358f58
