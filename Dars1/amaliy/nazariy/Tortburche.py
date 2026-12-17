class Tortburche:
    def __init__(self,eni,boyi):
        self.eni = eni
        self.boyi = boyi

    def malumot(self):
        print((self.eni + self.boyi) * 2)
        print(self.eni * self.boyi)

t1 = Tortburche(15,10)
t2 = Tortburche(12,14)

t1.malumot()
t2.malumot()

