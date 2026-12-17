
import sqlite3
from database.db_manager import DB_PATH

connection = sqlite3.connect(DB_PATH)

cursor = connection.cursor()

cursor.execute("""
    SELECT name FROM sqlite_master
    WHERE type = 'table'
""")

tables = cursor.fetchall()

print("Tables in database:")

for table in tables:
    print(table[0])

connection.close()
