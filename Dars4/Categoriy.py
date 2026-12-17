class Category:
    def __init__(self, nomi, limit):
        self.nomi = nomi
        self.limit = limit
    
    def malumot(self):
        print(f"Kategoriya: {self.nomi} - Limit: {self.limit} so'm")


class Expense:
    def __init__(self, name, amount, kategoriya: Category):
        self.name = name 
        self.amount = amount
        self.kategoriya = kategoriya

    def info(self):
        print(f"{self.name}: {self.amount} so'm [{self.kategoriya.nomi},Limit:{self.kategoriya.limit} so'm]")

    def malumot(self):
        self.info()


kat1 = Category("Oziq-Ovqat", 300_000)

x2 = Expense("Kino Chipta", 70_000, kat1)

kat1.malumot()

x2.info()
