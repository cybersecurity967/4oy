import sqlite3
from turtle import up

CREATE_DATABASE = """CREATE TABLE IF NOT EXISTS students_db(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL CHECK(age > 0),
    group_name TEXT NOT NULL,
    score INTEGER NOT NULL CHECK(score >= 0 AND score <= 100))"""


users = [("Jabbor",21,"Nodejs"),
         ("Xojiakbar",17,"Foundation"),
         ("Ilyosbek",16,"Foundation"),
         ("Akmaljon",16,"Foundation")]

if(len(users) == 0):
    print("Malumot yo'q")
else:
    print("""===============================""")
    for student in users:
        print("Ismi:", student[0])
        print("Yoshi:", student[1])
        print("Guruhi:", student[2])
        print("-" * 20)


one = int(input("""1. O'quvchi qo'shish
2. Barcha o'quvchilarni ko'rish
3. O'quvchi qidirish
4. O'quvchi ma'lumotlarini yangilash
5. O'quvchini o'chirish
0. Chiqish
Tanlang: """))

if one == 1:
    name = input("Ismni kiriting:")
    age = int(input("Yoshni kiriting:"))
    group = input("Guruhni kiriting: ")
    score = int(input("Balni kiriting: "))
elif one == 2:
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute(CREATE_DATABASE)
    cursor.execute("SELECT * FROM students_db")
    students = cursor.fetchall()
    if len(students) == 0:
        print("Malumot yo'q")
    else:
        for student in students:
            print(f"ID: {student[0]}, Ism: {student[1]}, Yosh: {student[2]}, Guruh: {student[3]}, Ball: {student[4]}")
    conn.close()


