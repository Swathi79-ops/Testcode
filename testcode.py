# sql_injection.py
import sqlite3

def init_db():
    conn = sqlite3.connect(":memory:")
    c = conn.cursor()
    c.execute("CREATE TABLE users(id INTEGER PRIMARY KEY, name TEXT, password TEXT)")
    c.execute("INSERT INTO users(name,password) VALUES ('alice','alicepwd')")
    conn.commit()
    return conn

def get_user_by_name(conn, name):
    # VULNERABLE: string formatting / concatenation into SQL
    query = "SELECT id, name FROM users WHERE name = '%s'" % name
    print("Running query:", query)
    cur = conn.cursor()
    cur.execute(query)   # -> SQL injection risk
    return cur.fetchall()

if __name__ == "__main__":
    conn = init_db()
    print(get_user_by_name(conn, "alice"))          # normal
    print(get_user_by_name(conn, "alice' OR '1'='1"))  # injection
