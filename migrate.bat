@echo off
cd /d "%~dp0"
python -c "import sqlite3,os;db='inventory.db' if os.path.exists('inventory.db') else None;conn=sqlite3.connect(db) if db else None;c=conn.cursor() if conn else None;c.execute('ALTER TABLE user ADD COLUMN is_default BOOLEAN DEFAULT 0') if c else None;c.execute('UPDATE user SET is_default=1 WHERE username=\"admin\"') if c else None;conn.commit() if conn else None;conn.close() if conn else None;print('Done')" 
python init_db.py
