class Moshn:
    def __init__(self,model,rang,narx,yil):
        self.model = model
        self.narx = narx
        self.rang = rang 
        self.yil = yil

    def malumot(self):
        print(self.model, self.rang, self.narx, self.yil)

car1 = Moshn("Koeniggseg Gemera", "Grey",300000,2025)
car2 = Moshn("BMW M4 G80", "White",150000,2020)
car3 = Moshn("BMW M5 F90", "Black",200000,2024)

car1.malumot()
car2.malumot()
car3.malumot()