class Student:
    def __init__(self, name, grade):
        self.name = name
        self.__grade = grade  

    def get_grade(self):
        return self.__grade

    def set_grade(self, new_grade):
        if new_grade < 0:
            return "This grade is under 0 please try again"
        elif new_grade > 100:
            return "This grade is above 100 please try again"
        else:
            self.__grade = new_grade
            return f"Baho muvaffaqiyatli yangilandi: {self.__grade}"

    def student_baho(self, baho):
        return self.set_grade(baho)


s1 = Student("Ali", 98)
s2 = Student("Vali", 0)

print(f"{s1.name}ning bahosi:", s1.get_grade())
print(s1.student_baho(baho=85))
print(s2.set_grade(-5))
print(s1.set_grade(128))
print("Oxirgi baho:", s1.get_grade())
