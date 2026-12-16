
import os
import shutil

from database import get_connection


print("Memory Manager Started")


# ==============================
# Add Memory
# ==============================

def add_memory(title, description, category_id, memory_type, file_path):

    conn = get_connection()
    cursor = conn.cursor()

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

    cursor.close()
    conn.close()

    print("Memory Added Successfully!")


# ==============================
# View Memories
# ==============================

def view_memories():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Memories")

    memories = cursor.fetchall()

    for memory in memories:
        print(memory)

    cursor.close()
    conn.close()


# ==============================
# Update Memory
# ==============================

def update_memory(memory_id, new_description):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
        UPDATE Memories
        SET Description = ?
        WHERE MemoryID = ?
    """

    cursor.execute(query, (new_description, memory_id))

    conn.commit()

    if cursor.rowcount > 0:
        print("Memory Updated Successfully!")
    else:
        print("Memory Not Found!")

    cursor.close()
    conn.close()


# ==============================
# Delete Memory
# ==============================

def delete_memory(memory_id):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
        DELETE FROM Memories
        WHERE MemoryID = ?
    """

    cursor.execute(query, (memory_id,))

    conn.commit()

    if cursor.rowcount > 0:
        print("Memory Deleted Successfully!")
    else:
        print("Memory Not Found!")

    cursor.close()
    conn.close()


# ==============================
# Upload File
# ==============================

def upload_file(source_path):

    if not os.path.exists(source_path):
        print("File Not Found!")
        return None

    file_name = os.path.basename(source_path)

    project_folder = os.path.dirname(os.path.abspath(__file__))

    files_folder = os.path.join(project_folder, "Files")

    os.makedirs(files_folder, exist_ok=True)

    destination_path = os.path.join(files_folder, file_name)

    shutil.copy2(source_path, destination_path)

    print("File Uploaded Successfully!")

    return destination_path


# ==============================
# Testing
# ==============================

if __name__ == "__main__":

    print("\n----- View Memories -----")
    view_memories()
