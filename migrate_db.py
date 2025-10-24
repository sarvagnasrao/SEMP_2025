import os
import sqlite3

os.chdir(os.path.dirname(os.path.abspath(__file__)))

db_file = "inventory.db"

if os.path.exists(db_file):
    print(f"Migrating existing database: {db_file}")
    conn = sqlite3.connect(db_file)
    cursor = conn.cursor()
    
    try:
        cursor.execute("ALTER TABLE user ADD COLUMN is_default BOOLEAN DEFAULT 0")
        print("✓ Added is_default column to user table")
    except sqlite3.OperationalError as e:
        if "duplicate column name" in str(e):
            print("✓ Column is_default already exists")
        else:
            print(f"Error: {e}")
    
    conn.commit()
    conn.close()
    print("✓ Migration completed")
else:
    print(f"Database file not found, creating new one...")

import init_db
init_db.init_database()
