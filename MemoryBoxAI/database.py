

import pyodbc


# ==============================
# Database Connection
# ==============================

def get_connection():

    connection_string = (
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=.;"
        "DATABASE=MemoryBoxAI;"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )

    connection = pyodbc.connect(connection_string)

    return connection
