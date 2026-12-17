import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="school_db",
    port=3306,
)

cur = conn.cursor()
cur.execute(
    "INSERT INTO students (name) VALUES (%s)",
    ("Jamshud",),
)
conn.commit()

cur.close()
conn.close()

