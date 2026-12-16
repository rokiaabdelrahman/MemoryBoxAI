import os
import shutil


print("Memory Manager Started")

from database import get_connection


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
    

# Call the function
add_memory(
    "Machine Learning",
    "Studying Linear Regression",
    1,
    "PDF",
    "Files/ML.pdf"
)


def view_memories():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Memories")

    memories = cursor.fetchall()

    for memory in memories:
        print(memory)

    cursor.close()
    conn.close()


view_memories()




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

    cursor.close()
    conn.close()

    print("Memory Updated Successfully!")

update_memory(
    5,
    "Studying Machine Learning and Linear Regression"
)

view_memories()

def delete_memory(memory_id):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
        DELETE FROM Memories
        WHERE MemoryID = ?
    """

    cursor.execute(query, (memory_id,))

    conn.commit()

    cursor.close()
    conn.close()

    print("Memory Deleted Successfully!")

delete_memory(9)

view_memories()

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

file_path = upload_file(
    r"C:\Users\Pc Store\Pictures\Screenshots\Screenshot 2026-12-12 155754.png"
)
print(file_path)



file_path = r"C:\Users\Pc Store\Downloads\seconed year courses\my track\C#\MemoryBoxAI\MemoryBoxAI\Files\Screenshot 2026-12-12 155754.png"

add_memory(
    "My Screenshot",
    "Uploaded screenshot",
    1,
    "Image",
    file_path
)