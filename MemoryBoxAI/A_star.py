import heapq
from heuristic import heuristic


def a_star(graph, start, goal):

    if start not in graph or goal not in graph:
        return None, float("inf"), 0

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

        for neighbor, cost in graph.get(current_node, []):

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


    
