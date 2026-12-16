
from database import get_connection


def get_memory_features(memory_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT CategoryID
        FROM Memories
        WHERE MemoryID = ?
    """, (memory_id,))

    row = cursor.fetchone()

    if row is None:
        cursor.close()
        connection.close()
        return None, set()

    category_id = row[0]

    cursor.execute("""
        SELECT TagID
        FROM MemoryTags
        WHERE MemoryID = ?
    """, (memory_id,))

    tags = {row[0] for row in cursor.fetchall()}

    cursor.close()
    connection.close()

    return category_id, tags


def heuristic(current, goal):

    current_category, current_tags = get_memory_features(current)
    goal_category, goal_tags = get_memory_features(goal)

    if current_category is None or goal_category is None:
        return 1

    category_difference = (
        0 if current_category == goal_category else 1
    )

    shared_tags = current_tags.intersection(goal_tags)
    all_tags = current_tags.union(goal_tags)

    if not all_tags:
        tag_difference = 0
    else:
        similarity = len(shared_tags) / len(all_tags)
        tag_difference = 1 - similarity

    return category_difference + tag_difference

