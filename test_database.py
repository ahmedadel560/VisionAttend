import sqlite3
from config.settings import DB_PATH

connection = sqlite3.connect(DB_PATH)
cursor = connection.cursor()

cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    ORDER BY name
""")

print("Database Tables:")
for table in cursor.fetchall():
    print("-", table[0])

connection.close()
