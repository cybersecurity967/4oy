class Pc:
    def __init__(self, model, rang, narx, ram, protsessor):
        self.model = model
        self.rang = rang
        self.narx = narx
        self.ram = ram
        self.protsessor = protsessor

    def malumot(self):
        print(f"Modeli: {self.model}, Rangi: {self.rang}, Narxi: {self.narx}$, RAM: {self.ram}GB, Protsessor: {self.protsessor}")


pc1 = Pc(model="HP", rang="Black", narx=120, ram=16, protsessor="Intel Core i5-14400F")
pc2 = Pc(model="Asus", rang="Grey", narx=3000, ram=64, protsessor="AMD Ryzen 7 9800X3D")
pc3 = Pc(model="Lenovo", rang="White", narx=1200, ram=8, protsessor="Intel Core i5-8852H")

pc1.malumot()
pc2.malumot()
pc3.malumot()