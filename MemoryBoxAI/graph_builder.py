

from database import get_connection


# ==============================
# Get Memories from Database
# ==============================

def get_memories():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT MemoryID, Title
        FROM Memories
    """)

    rows = cursor.fetchall()

    memories = {}

    for row in rows:
        memories[row[0]] = row[1]

    cursor.close()
    connection.close()

    return memories


# ==============================
# Get Connections from Database
# ==============================

def get_connections():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT MemoryID1, MemoryID2, Cost
        FROM MemoryConnections
    """)

    rows = cursor.fetchall()

    connections = []

    for row in rows:
        connections.append((row[0], row[1], row[2]))

    cursor.close()
    connection.close()

    return connections


# ==============================
# Build Graph
# ==============================

def build_graph(memories, connections):

    graph = {}

    for memory_id in memories:
        graph[memory_id] = []

    for memory1, memory2, cost in connections:

        if memory1 not in memories or memory2 not in memories:
            continue

        if cost <= 0 or memory1 == memory2:
            continue

        if any(neighbor == memory2 for neighbor, _ in graph[memory1]):
            continue

        graph[memory1].append((memory2, cost))
        graph[memory2].append((memory1, cost))

    return graph


# ==============================
# Get Data and Build Graph
# ==============================

if __name__ == "__main__":
    memories = get_memories()
    connections = get_connections()
    graph = build_graph(memories, connections)

    
# ==============================
# Display Graph
# ==============================

for memory_id, neighbors in graph.items():

    print(memories[memory_id], "->")

    for neighbor, cost in neighbors:
        print("   ", memories[neighbor], "Cost:", cost)

