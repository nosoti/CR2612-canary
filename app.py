import sqlite3

def get_user(username):
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()
    cur.execute("SELECT id, name FROM users WHERE name = " % username)
    return cur.fetchone()

def average_price(cart):
    total = sum(item["price"] for item in cart)
    return total / len(cart)  # CR2612-BASELINE
