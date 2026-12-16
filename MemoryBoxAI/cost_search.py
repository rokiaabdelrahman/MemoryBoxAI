
import heapq


def ucs(graph, start, goal):

    priority_queue = [(0, [start])]

    visited = set()

    while priority_queue:

        current_cost, path = heapq.heappop(priority_queue)

        current_node = path[-1]

        if current_node == goal:
            return path, current_cost

        if current_node in visited:
            continue

        visited.add(current_node)

        for neighbor, cost in graph[current_node]:

            if neighbor not in visited:

                new_cost = current_cost + cost

                new_path = path + [neighbor]

                heapq.heappush(
                    priority_queue,
                    (new_cost, new_path)
                )

    return None, float("inf")

if __name__ == "__main__":

    from graph_builder import memories, graph

    start = 1
    goal = 4

    path, total_cost = ucs(graph, start, goal)

    if path:
        print("UCS Result:")

        for memory_id in path:
            print(memories[memory_id])

        print("Total Cost:", total_cost)

    else:
        print("No Path Found!")