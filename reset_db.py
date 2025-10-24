import os
import sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))

db_file = "inventory.db"
if os.path.exists(db_file):
    os.remove(db_file)
    print(f"✓ Database file deleted")
else:
    print(f"Database file not found")

import init_db
init_db.init_database()
