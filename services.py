from db import get_connection

def add_client(data):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO clients (name, age, weight, goal)
    VALUES (?, ?, ?, ?)
    """, (data["name"], data["age"], data["weight"], data["goal"]))

    conn.commit()
    conn.close()

def get_clients():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM clients")
    rows = cursor.fetchall()

    conn.close()

    return rows