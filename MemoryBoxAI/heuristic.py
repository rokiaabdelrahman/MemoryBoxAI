
from database import get_connection


# Store all memory features in one dictionary
_memory_features_cache = None


def load_memory_features():

    global _memory_features_cache

    if _memory_features_cache is not None:
        return _memory_features_cache

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT
                M.MemoryID,
                M.CategoryID,
                MT.TagID
            FROM Memories M
            LEFT JOIN MemoryTags MT
                ON M.MemoryID = MT.MemoryID
        """)

        rows = cursor.fetchall()

        _memory_features_cache = {}

        for memory_id, category_id, tag_id in rows:

            if memory_id not in _memory_features_cache:
                _memory_features_cache[memory_id] = {
                    "category": category_id,
                    "tags": set()
                }

            if tag_id is not None:
                _memory_features_cache[memory_id]["tags"].add(tag_id)

        return _memory_features_cache

    finally:
        cursor.close()
        connection.close()


def refresh_memory_features():

    global _memory_features_cache

    _memory_features_cache = None


def get_memory_features(memory_id):

    features = load_memory_features()

    if memory_id not in features:
        return None, set()

    category_id = features[memory_id]["category"]
    tags = features[memory_id]["tags"]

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


   
