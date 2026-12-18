from collections import deque


def bfs(graph, start, goal):
    if start not in graph or goal not in graph:
        return None, 0, 0

    queue = deque([[start]])
    visited = {start}
    nodes_visited = 0

    while queue:
        path = queue.popleft()
        current = path[-1]
        nodes_visited += 1

        if current == goal:
            cost = 0
            for i in range(len(path) - 1):
                for neighbor, weight in graph[path[i]]:
                    if neighbor == path[i + 1]:
                        cost += weight
                        break

            return path, cost, nodes_visited

        for neighbor, weight in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])

    return None, 0, nodes_visited


def dfs(graph, start, goal):
    if start not in graph or goal not in graph:
        return None, 0, 0

    stack = [[start]]
    visited = set()
    nodes_visited = 0

    while stack:
        path = stack.pop()
        current = path[-1]

        if current in visited:
            continue

        visited.add(current)
        nodes_visited += 1

        if current == goal:
            cost = 0
            for i in range(len(path) - 1):
                for neighbor, weight in graph[path[i]]:
                    if neighbor == path[i + 1]:
                        cost += weight
                        break

            return path, cost, nodes_visited

        for neighbor, weight in reversed(graph[current]):
            if neighbor not in visited:
                stack.append(path + [neighbor])

    return None, 0, nodes_visited

