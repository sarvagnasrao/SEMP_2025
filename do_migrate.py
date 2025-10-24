#!/usr/bin/env python
import sys
import os

__file__ = os.path.abspath(__file__)
os.chdir(os.path.dirname(__file__))
sys.path.insert(0, os.getcwd())

import sqlite3
from config import DevelopmentConfig

db_url = DevelopmentConfig.SQLALCHEMY_DATABASE_URI
db_path = db_url.replace('sqlite:///', '')

print(f"Database path: {db_path}")

if os.path.exists(db_path):
    try:
        conn = sqlite3.connect(db_path)
        c = conn.cursor()
        
        # Check if column exists
        c.execute("PRAGMA table_info(user)")
        columns = {col[1] for col in c.fetchall()}
        
        if 'is_default' not in columns:
            c.execute("ALTER TABLE user ADD COLUMN is_default BOOLEAN DEFAULT 0")
            print("Added is_default column")
        
        c.execute("UPDATE user SET is_default = 1 WHERE username = 'admin'")
        print("Marked admin as default")
        
        conn.commit()
        conn.close()
        print("Migration completed successfully!")
        
    except sqlite3.OperationalError as e:
        if "duplicate column" in str(e):
            print("Column already exists, skipping...")
        else:
            print(f"Database error: {e}")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
