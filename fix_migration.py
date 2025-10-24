import sqlite3
import os

os.chdir(os.path.dirname(__file__))

try:
    if os.path.exists("inventory.db"):
        conn = sqlite3.connect("inventory.db")
        c = conn.cursor()
        c.execute("ALTER TABLE user ADD COLUMN is_default BOOLEAN DEFAULT 0")
        c.execute("UPDATE user SET is_default = 1 WHERE username = 'admin' LIMIT 1")
        conn.commit()
        conn.close()
        print("Migration done")
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")

if __name__ == "__main__":
    from init_db import init_database
    init_database()
