import sqlite3

def get_user(username):
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()
    cur.execute("SELECT id, name FROM users WHERE name = '%s'" % username)
    return cur.fetchone()

def load_config(path):
    with open(path) as f:
        return eval(f.read())
