import sqlite3

conn = sqlite3.connect("School.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(50) NOT NULL,
    age INTEGER,
    course Varchar(50)
) 
""");

conn.commit()
conn.close()
print("Jadval tayyor!")

