## bfs dfs
from collections import deque

# BFS
def bfs(graph, start, goal):

    queue = deque([(start, [start], 0)])

    visited = {start}

    nodes_visited = 0
<<<<<<< HEAD

=======
>>>>>>> 9ea3711984d5f40c731cc8f1298bbfa7731213f0
    while queue:

        current_node, path, current_cost = queue.popleft()
        nodes_visited += 1

        nodes_visited += 1

        if current_node == goal:
            return path, current_cost, nodes_visited

        for neighbor, cost in graph[current_node]:

            if neighbor not in visited:

                visited.add(neighbor)

                new_path = path + [neighbor]

                new_cost = current_cost + cost

                queue.append((neighbor, new_path, new_cost))

    return None, float("inf"), nodes_visited

# DFS
def dfs(graph, start, goal):

    stack = [(start, [start], 0)]

    visited = set()
    

    nodes_visited = 0

    while stack:

        current_node, path, current_cost = stack.pop()
        nodes_visited += 1

        if current_node in visited:
            continue

        visited.add(current_node)



        if current_node == goal:
            return path, current_cost, nodes_visited

        for neighbor, cost in graph[current_node]:

            if neighbor not in visited:

                new_path = path + [neighbor]

                new_cost = current_cost + cost

                stack.append((neighbor, new_path, new_cost))

    return None, float("inf"), nodes_visited

