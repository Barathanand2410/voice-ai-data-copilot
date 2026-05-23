import sqlite3

DATABASE_PATH = "data/voice_ai.db"


# ==========================================
# DATABASE CONNECTION
# ==========================================
def get_connection():

    conn = sqlite3.connect(DATABASE_PATH)

    conn.row_factory = sqlite3.Row

    return conn


# ==========================================
# INITIALIZE DATABASE
# ==========================================
def initialize_database():

    conn = get_connection()

    cursor = conn.cursor()

    # QUERY HISTORY TABLE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS query_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        query TEXT,
        sql_query TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()

    conn.close()

    print("\n[DATABASE INITIALIZED]")


# ==========================================
# GET DATABASE SCHEMA
# ==========================================
def get_schema():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type='table'
    """)

    tables = cursor.fetchall()

    schema = {}

    for table in tables:

        table_name = table["name"]

        cursor.execute(f"PRAGMA table_info({table_name})")

        columns = cursor.fetchall()

        schema[table_name] = [
            column["name"] for column in columns
        ]

    conn.close()

    return schema


# ==========================================
# EXECUTE SQL QUERY
# ==========================================
def execute_query(sql_query):

    try:

        conn = get_connection()

        sql_query = sql_query.strip()

        # EXTRACT SELECT QUERY
        if "SELECT" in sql_query.upper():

            sql_query = sql_query[
                sql_query.upper().find("SELECT"):
            ]

        print("\n========================")
        print("FINAL SQL")
        print("========================")
        print(sql_query)

        # SAFETY CHECK
        if not sql_query.lower().startswith("select"):

            return {
                "success": False,
                "error": "Only SELECT queries are allowed",
                "data": []
            }

        cursor = conn.cursor()

        cursor.execute(sql_query)

        rows = cursor.fetchall()

        data = [dict(row) for row in rows]

        conn.close()

        return {
            "success": True,
            "data": data
        }

    except Exception as e:

        return {
            "success": False,
            "error": str(e),
            "data": []
        }


# ==========================================
# SAVE QUERY HISTORY
# ==========================================
def save_query_history(user_query, sql_query):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO query_history(query, sql_query)
        VALUES (?, ?)
        """,
        (user_query, sql_query)
    )

    conn.commit()

    conn.close()


# ==========================================
# GET HISTORY
# ==========================================
def get_history():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM query_history
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    history = [dict(row) for row in rows]

    conn.close()

    return history


# ==========================================
# DELETE HISTORY ITEM
# ==========================================
def delete_history_item(history_id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM query_history WHERE id=?",
        (history_id,)
    )

    conn.commit()

    conn.close()


# ==========================================
# CLEAR HISTORY
# ==========================================
def clear_history():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("DELETE FROM query_history")

    conn.commit()

    conn.close()