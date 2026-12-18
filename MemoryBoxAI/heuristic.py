
from database import get_connection


# ==============================
# Get Memory Features
# ==============================

def get_memory_features(memory_id):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT M.CategoryID, MT.TagID
            FROM Memories M
            LEFT JOIN MemoryTags MT
                ON M.MemoryID = MT.MemoryID
            WHERE M.MemoryID = ?
        """, memory_id)

        rows = cursor.fetchall()

        if not rows:
            return None, set()

        category_id = rows[0][0]

        tags = {
            row[1]
            for row in rows
            if row[1] is not None
        }

        return category_id, tags

    finally:
        cursor.close()
        connection.close()


# ==============================
# Heuristic Function
# ==============================

def heuristic(current, goal):

    current_category, current_tags = get_memory_features(current)

    goal_category, goal_tags = get_memory_features(goal)

    # Handle missing memories
    if current_category is None or goal_category is None:
        return 1

    # Category Difference
    category_distance = (
        0 if current_category == goal_category else 1
    )

    # Jaccard Tag Distance
    union = current_tags | goal_tags
    intersection = current_tags & goal_tags

    if len(union) == 0:
        tag_distance = 0
    else:
        tag_distance = 1 - (
            len(intersection) / len(union)
        )

    # Total Heuristic
    return category_distance + tag_distance


