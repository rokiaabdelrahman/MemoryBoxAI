
from unittest.mock import MagicMock, patch

from memory_manager import add_memory


@patch("memory_manager.get_connection")
def test_add_memory(mock_get_connection):
    mock_conn = MagicMock()
    mock_cursor = MagicMock()

    mock_get_connection.return_value = mock_conn
    mock_conn.cursor.return_value = mock_cursor

    add_memory(
        "Testing Memory",
        "This is a test memory",
        1,
        "Text",
        "Files/AI_Lecture.pdf"
    )

    mock_cursor.execute.assert_called_once()
    mock_conn.commit.assert_called_once()
    mock_conn.close.assert_called_once()
