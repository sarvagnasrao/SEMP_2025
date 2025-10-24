#!/usr/bin/env python
import os
import sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))

db_file = "inventory.db"

if os.path.exists(db_file):
    try:
        os.remove(db_file)
        print(f"✓ Deleted {db_file}")
    except Exception as e:
        print(f"✗ Error deleting database: {e}")
        sys.exit(1)

print("\nInitializing fresh database...")
import init_db
init_db.init_database()
