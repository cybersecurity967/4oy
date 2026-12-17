class Moshn:
    def __init__(self, model, rang, narx, yil):
        self.model = model
        self.rang = rang
        self.narx = narx
        self.yil = yil

    def malumot(self):
        print(f"Modeli: {self.model}, Rangi: {self.rang}, Narxi: {self.narx}$, Yili: {self.yil}")


car1 = Moshn("Koenigsegg Jesko", "Grey", 300000, 2025)
car2 = Moshn("Porsche 911 RS", "White", 150000, 2020)
car3 = Moshn("BMW M5 F90", "Black", 200000, 2024)

car1.malumot()
car2.malumot()
car3.malumot()