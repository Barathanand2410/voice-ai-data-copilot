from app.db.database import get_connection

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # Create tables
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        id INTEGER PRIMARY KEY,
        name TEXT,
        city TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY,
        customer_id INTEGER,
        amount REAL,
        date TEXT,
        FOREIGN KEY(customer_id) REFERENCES customers(id)
    )
    """)

    # Insert sample data
    cursor.execute("DELETE FROM customers")
    cursor.execute("DELETE FROM orders")

    customers = [
        (1, "Alice", "Bangalore"),
        (2, "Bob", "Mumbai"),
        (3, "Charlie", "Delhi")
    ]

    orders = [
        (1, 1, 500.0, "2024-01-01"),
        (2, 1, 300.0, "2024-02-01"),
        (3, 2, 700.0, "2024-03-01")
    ]

    cursor.executemany("INSERT INTO customers VALUES (?, ?, ?)", customers)
    cursor.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", orders)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print("Database initialized!")