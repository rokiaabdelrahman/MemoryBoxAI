
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    send_from_directory,
    flash
)

from werkzeug.utils import secure_filename
from database import get_connection
from graph_builder import get_memories, get_connections, build_graph
from search_engine import search_memory
from evaluation import compare_algorithms
from memory_manager import delete_memory as delete_memory_record

import os


app = Flask(__name__)
app.secret_key = "memory-box-secret-key"

UPLOAD_FOLDER = "Files"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ==============================
# Uploaded Files
# ==============================

@app.route("/Files/<filename>")
def uploaded_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)


# ==============================
# Home
# ==============================

@app.route("/")
def home():
    return render_template("index.html")


# ==============================
# Memories Page
# ==============================

@app.route("/memories")
def memories():
    return render_template("memories.html")


# ==============================
# Add Memory
# ==============================

@app.route("/add-memory", methods=["POST"])
def add_memory():

    title = request.form["title"]
    description = request.form.get("description", "")
    category_id = request.form["category_id"]
    memory_type = request.form["memory_type"]

    uploaded_file = request.files.get("memory_file")

    if uploaded_file and uploaded_file.filename:

        filename = secure_filename(uploaded_file.filename)

        if filename:
            name, extension = os.path.splitext(filename)
            file_path = os.path.join(UPLOAD_FOLDER, filename)

            counter = 1

            while os.path.exists(file_path):
                new_filename = f"{name}_{counter}{extension}"
                file_path = os.path.join(UPLOAD_FOLDER, new_filename)
                counter += 1

            uploaded_file.save(file_path)
            file_path = file_path.replace("\\", "/")

        else:
            file_path = "None"

    else:
        file_path = "None"

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO Memories
        (Title, Description, CategoryID, MemoryType, FilePath, CreatedAt)
        VALUES (?, ?, ?, ?, ?, GETDATE())
    """, title, description, category_id, memory_type, file_path)

    conn.commit()
    cursor.close()
    conn.close()

    return redirect(url_for("memories"))


# ==============================
# View Memories
# ==============================

@app.route("/view-memories")
def view_memories():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT M.MemoryID, M.Title, M.Description,
               C.CategoryName, M.MemoryType, M.CreatedAt,
               M.FilePath
        FROM Memories M
        INNER JOIN Categories C
        ON M.CategoryID = C.CategoryID
        ORDER BY M.CreatedAt DESC
    """)

    memories = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "view_memories.html",
        memories=memories
    )


# ==============================
# Delete Memory
# ==============================

@app.route("/delete-memory/<int:memory_id>", methods=["POST"])
def delete_memory(memory_id):

    try:
        delete_memory_record(memory_id)
        flash("Memory deleted successfully!", "success")

    except Exception as e:
        print("Error deleting memory:", e)
        flash("Failed to delete memory. Please try again.", "error")

    return redirect(url_for("view_memories"))


# ==============================
# Edit Memory
# ==============================

@app.route("/edit-memory/<int:memory_id>")
def edit_memory(memory_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT MemoryID, Title, Description, CategoryID, MemoryType
        FROM Memories
        WHERE MemoryID = ?
    """, memory_id)

    memory = cursor.fetchone()

    cursor.close()
    conn.close()

    return render_template(
        "edit_memory.html",
        memory=memory
    )


# ==============================
# Update Memory
# ==============================

@app.route("/update-memory/<int:memory_id>", methods=["POST"])
def update_memory(memory_id):

    title = request.form["title"]
    description = request.form.get("description", "")
    category_id = request.form["category_id"]
    memory_type = request.form["memory_type"]

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE Memories
        SET Title = ?,
            Description = ?,
            CategoryID = ?,
            MemoryType = ?
        WHERE MemoryID = ?
    """, title, description, category_id, memory_type, memory_id)

    conn.commit()
    cursor.close()
    conn.close()

    return redirect(url_for("view_memories"))


# ==============================
# Search Memories
# ==============================

@app.route("/search", methods=["GET", "POST"])
def search():

    memories = {}
    result = None
    error = None

    if request.method == "POST":

        try:
            start = int(request.form["start"])
            goal = int(request.form["goal"])
            algorithm = request.form["algorithm"]

            memories = get_memories()
            connections = get_connections()
            graph = build_graph(memories, connections)

            result = search_memory(
                graph,
                start,
                goal,
                algorithm
            )

        except ValueError as e:
            error = str(e)

    else:
        memories = get_memories()

    return render_template(
        "search.html",
        result=result,
        memories=memories,
        error=error
    )


# ==============================
# Evaluation
# ==============================

@app.route("/evaluation", methods=["GET", "POST"])
def evaluation():

    memories = get_memories()
    results = None
    error = None

    if request.method == "POST":

        try:
            start = int(request.form["start"])
            goal = int(request.form["goal"])

            connections = get_connections()
            graph = build_graph(memories, connections)

            if start not in memories or goal not in memories:
                raise ValueError(
                    "Start or Goal Memory does not exist."
                )

            results = compare_algorithms(
                graph,
                start,
                goal
            )

        except ValueError as e:
            error = str(e)

    return render_template(
        "evaluation.html",
        memories=memories,
        results=results,
        error=error
    )


# ==============================
# Run Application
# ==============================

if __name__ == "__main__":
    app.run(debug=True)



   
    
