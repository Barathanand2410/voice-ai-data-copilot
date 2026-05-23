import sqlite3
import os

DB_PATH = "data/sample.db"

def get_connection():
    os.makedirs("data", exist_ok=True)  # 🔥 auto-create folder
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn