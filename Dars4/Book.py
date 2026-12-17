class Book:
    def __init__(self, title, author, year, is_available=True):
        self.title = title
        self.author = author
        self.year = year
        self.is_available = is_available

    def show_info(self):
        holat = "Mavjud" if self.is_available else "Band"
        print(f"Title: {self.title} | Author: {self.author} |  [{self.year}-year] | Holati: {holat}")

    def borrow_book(self):
        if self.is_available:
            self.is_available = False
            print(f"'{self.title}' kitobi muvaffaqiyatli olindi.")
            return True
        else:
            print(f"Bu kitob ('{self.title}') hozir mavjud emas.")
            return False

    def return_book(self):
        self.is_available = True
        print(f"'{self.title}' kutubxonaga qaytarildi.")


class Student:
    def __init__(self,name,student_id,borrowed_books):
        self.name = name
        self.student_id = student_id
        self.borrowed_books = []

    def show_info(self):
        print(f"Student Name: {self.name} | Student ID: {self.student_id} | Borrowed Book: {self.borrowed_books}")

    def take_book(self):
        pass


book1 = Book("Atomic Habits", "James Clear", 2018)
book2 = Book("Python", "John Smith", 2024)
book3 = Book("Clean Code", "Robert Martin", 2008)

book1.borrow_book()
book1.show_info()
book1.return_book()
