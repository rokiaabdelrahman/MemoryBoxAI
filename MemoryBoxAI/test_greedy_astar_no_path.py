
import greedy_search as greedy_module
import A_star as astar_module


# Temporary Heuristic for Testing
def test_heuristic(current, goal):
    return 0


# Use temporary Heuristic without changing original files
greedy_module.heuristic = test_heuristic
astar_module.heuristic = test_heuristic


# Two disconnected groups
graph = {
    "A": [("B", 2)],
    "B": [("A", 2)],
    "C": [("D", 1)],
    "D": [("C", 1)]
}

start = "A"
goal = "D"


print("----- Greedy Search -----")
print(greedy_module.greedy_search(graph, start, goal))


print("\n----- A* -----")
print(astar_module.a_star(graph, start, goal))
