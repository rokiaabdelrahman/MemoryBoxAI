
import greedy_search as greedy_module
import A_star as astar_module


# Temporary Heuristic for Testing
def test_heuristic(current, goal):
    values = {
        "A": 0,
        "B": 0,
        "C": 1,
        "D": 0
    }
    return values.get(current, 0)


# Replace heuristic only during this test
greedy_module.heuristic = test_heuristic
astar_module.heuristic = test_heuristic


# Test Graph
graph = {
    "A": [("B", 1), ("C", 5)],
    "B": [("A", 1), ("D", 10)],
    "C": [("A", 5), ("D", 1)],
    "D": [("B", 10), ("C", 1)]
}

start = "A"
goal = "D"


print("----- Greedy Search -----")
print(greedy_module.greedy_search(graph, start, goal))


print("\n----- A* -----")
print(astar_module.a_star(graph, start, goal))
