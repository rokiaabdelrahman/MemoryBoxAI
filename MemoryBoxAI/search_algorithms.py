

from collections import deque


# BFS
def bfs(graph, start, goal):
    if start not in graph or goal not in graph:
        return None, float("inf"), 0
    queue = deque([(start, [start], 0)])

    visited = {start}
    nodes_visited = 0

    while queue:

        current_node, path, current_cost = queue.popleft()

        nodes_visited += 1

        if current_node == goal:
            return path, current_cost, nodes_visited

        for neighbor, cost in graph[current_node]:

            if neighbor not in visited:

                visited.add(neighbor)

                new_path = path + [neighbor]
                new_cost = current_cost + cost

                queue.append(
                    (neighbor, new_path, new_cost)
                )

    return None, float("inf"), nodes_visited

<<<<<<< HEAD
=======
    return None, float("inf"), nodes_visited
>>>>>>> 7c3020550f1f9f55e76da0aba1fc11ff59358f58


# DFS
def dfs(graph, start, goal):
    if start not in graph or goal not in graph:
        return None, float("inf"), 0
    stack = [(start, [start], 0)]

    visited = set()

    nodes_visited = 0

    while stack:

        current_node, path, current_cost = stack.pop()

        if current_node in visited:
            continue

        visited.add(current_node)
        nodes_visited += 1

        if current_node == goal:
            return path, current_cost, nodes_visited

        nodes_visited += 1

        if current_node == goal:
            return path, current_cost, nodes_visited

        for neighbor, cost in graph[current_node]:

            if neighbor not in visited:

                new_path = path + [neighbor]
                new_cost = current_cost + cost

                stack.append(
                    (neighbor, new_path, new_cost)
                )

    return None, float("inf"), nodes_visited
