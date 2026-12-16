
import pyodbc

def get_connection():
    connection = pyodbc.connect(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=.;"
        "DATABASE=MemoryBoxAI;"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )

    return connection


try:
    conn = get_connection()
    print("Database Connected Successfully!")
    conn.close()

except Exception as e:
    print("Connection Error:", e)
