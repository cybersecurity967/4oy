import sqlite3
connect = sqlite3.connect("School.db")
cursor = connect.cursor()

cursor.execute(
    "INSERT INTO students(name, age, course) VALUES(?,?,?)",
    ('Ali', 20, "Python")
)
connect.commit()

cursor.execute("SELECT id,name,age,course FROM students")
for row in cursor.fetchall():
    print(row)

connect.close()

import sqlite3

connect = sqlite3.connect("School.db")
cursor = connect.cursor()

cursor.execute(
    "UPDATE students SET age = ? WHERE id = ?",
    (21,1)
)

cursor.execute("DELETE FROM students WHERE id = ?", (2,))
connect.commit()
connect.close()
