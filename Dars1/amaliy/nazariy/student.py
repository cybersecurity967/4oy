class Student:
    def __init__(self, name, surname, age, group, grades):
        self.name = name
        self.surname = surname
        self.age = age
        self.group = group
        if isinstance(grades, list):
            self.grades = grades
        else:
            self.grades = [grades]

    def malumotla(self):
        print(f"Ism: {self.name}, Familiya: {self.surname}, Yoshi: {self.age}, Guruhi: {self.group}, Baholari: {self.grades}, O'rtacha baho: {self.average_grade():.1f}")

    def add_grade(self, new_grade):
        self.grades.append(new_grade)

    def average_grade(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)


student1 = Student("Ali", "Valiyev", 17, "Python-01", [5])
student2 = Student("Madina", "Karimova", 18, "Python-01", [5])
student3 = Student("Jasur", "Toshmatov", 19, "Python-02", [4])
student4 = Student("Zilola", "Rahmonova", 17, "Python-01", [5])
student5 = Student("Sardor", "Nazarov", 20, "Python-03", [3])

student1.add_grade(4)
student1.add_grade(5)

print(f"{student1.name}ning o'rtacha bahosi: {student1.average_grade():.2f}\n")

student1.malumotla()
student2.malumotla()
student3.malumotla()
student4.malumotla()
student5.malumotla()
