#!/usr/bin/env python
"""Simple migration script"""
import os
import sqlite3
import sys

try:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    db_file = "inventory.db"
    
    if not os.path.exists(db_file):
        print(f"Database not found at {os.path.abspath(db_file)}")
        sys.exit(1)
    
    print(f"Connecting to {os.path.abspath(db_file)}")
    conn = sqlite3.connect(db_file)
    cursor = conn.cursor()
    
    # Check if column already exists
    cursor.execute("PRAGMA table_info(user)")
    columns = [column[1] for column in cursor.fetchall()]
    
    if 'is_default' in columns:
        print("✓ Column is_default already exists")
    else:
        cursor.execute("ALTER TABLE user ADD COLUMN is_default BOOLEAN DEFAULT 0")
        print("✓ Added is_default column")
    
    # Mark default admin
    cursor.execute("UPDATE user SET is_default = 1 WHERE username = 'admin' AND is_default = 0")
    print("✓ Marked default admin")
    
    conn.commit()
    conn.close()
    print("✓ Migration successful!")
    
except Exception as e:
    print(f"Error: {e}", file=sys.stderr)
    import traceback
    traceback.print_exc()
    sys.exit(1)
