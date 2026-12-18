
import os
import shutil

from database import get_connection


# ==============================
# Add Memory
# ==============================

def add_memory(title, description, category_id, memory_type, file_path):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        query = """
            INSERT INTO Memories
            (Title, Description, CategoryID, MemoryType, FilePath)
            VALUES (?, ?, ?, ?, ?)
        """

        cursor.execute(
            query,
            (title, description, category_id, memory_type, file_path)
        )

        conn.commit()
        print("Memory Added Successfully!")

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()


# ==============================
# View Memories
# ==============================

def view_memories():

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("SELECT * FROM Memories")
        memories = cursor.fetchall()

        for memory in memories:
            print(memory)

        return memories

    finally:
        cursor.close()
        conn.close()


# ==============================
# Update Memory
# ==============================

def update_memory(memory_id, new_description):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        query = """
            UPDATE Memories
            SET Description = ?
            WHERE MemoryID = ?
        """

        cursor.execute(query, (new_description, memory_id))

        if cursor.rowcount > 0:
            conn.commit()
            print("Memory Updated Successfully!")
        else:
            conn.rollback()
            print("Memory Not Found!")

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()


# ==============================
# Delete Memory
# ==============================

def delete_memory(memory_id):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            DELETE FROM MemoryTags
            WHERE MemoryID = ?
        """, (memory_id,))

        cursor.execute("""
            DELETE FROM MemoryConnections
            WHERE MemoryID1 = ? OR MemoryID2 = ?
        """, (memory_id, memory_id))

        cursor.execute("""
            DELETE FROM Memories
            WHERE MemoryID = ?
        """, (memory_id,))

        if cursor.rowcount > 0:
            conn.commit()
            print("Memory Deleted Successfully!")
        else:
            conn.rollback()
            print("Memory Not Found!")

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()


# ==============================
# Upload File
# ==============================

def upload_file(source_path):

    if not os.path.isfile(source_path):
        print("File Not Found!")
        return None

    file_name = os.path.basename(source_path)

    project_folder = os.path.dirname(os.path.abspath(__file__))
    files_folder = os.path.join(project_folder, "Files")

    os.makedirs(files_folder, exist_ok=True)

    destination_path = os.path.join(files_folder, file_name)

    if os.path.exists(destination_path):
        name, extension = os.path.splitext(file_name)
        counter = 1

        while os.path.exists(destination_path):
            new_name = f"{name}_{counter}{extension}"
            destination_path = os.path.join(files_folder, new_name)
            counter += 1

    shutil.copy2(source_path, destination_path)

    print("File Uploaded Successfully!")

    return destination_path


# ==============================
# Testing
# ==============================

if __name__ == "__main__":

    print("\n----- View Memories -----")
    view_memories()

