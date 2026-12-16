
import greedy_search as greedy_module
import A_star as astar_module


# Temporary Heuristic
def test_heuristic(current, goal):
    return 0


greedy_module.heuristic = test_heuristic
astar_module.heuristic = test_heuristic


graph = {
    "A": [("B", 2)],
    "B": [("A", 2)]
}

start = "A"
goal = "A"


print("----- Greedy Search -----")
print(greedy_module.greedy_search(graph, start, goal))

print("\n----- A* -----")
print(astar_module.a_star(graph, start, goal))
