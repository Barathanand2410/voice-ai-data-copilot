import sqlite3

DB_PATH = "sample.db"

def get_database_schema():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    schema = {}

    # =========================
    # GET TABLES
    # =========================

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type='table'
    """)

    tables = cursor.fetchall()

    # =========================
    # GET COLUMNS
    # =========================

    for table in tables:

        table_name = table[0]

        cursor.execute(
            f"PRAGMA table_info({table_name})"
        )

        columns = cursor.fetchall()

        schema[table_name] = [
            column[1]
            for column in columns
        ]

    conn.close()

    return schema