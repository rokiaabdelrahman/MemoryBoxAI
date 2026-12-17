
from memory_manager import add_memory, view_memories

add_memory(
    "Testing Memory",
    "This is a test memory",
    1,
    "Text",
    "Files/AI_Lecture.pdf"
)

print("\n----- Memories After Adding -----")
view_memories()

