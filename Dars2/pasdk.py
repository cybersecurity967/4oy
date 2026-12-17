class Hayvon:
    def __init__(self, ism, yosh, rang):
        self.ism = ism
        self.yosh = yosh
        self.rang = rang
    
    def yugurish(self):
        print(f"{self.ism} - Yugurmoqda 👟")
    
    def ovqatlanish(self):
        print(f"{self.ism} - Ovqatlanmoqda 🍽")

class Yolbars(Hayvon):
    def ov_qilish(self):
        print(f"{self.ism} - Ovga chiqdi 🐅")

class Mushuk(Hayvon):
    pass

y1 = Yolbars("Olapar", 4, "sariq")
y1.ovqatlanish()
y1.ov_qilish()

m1 = Mushuk("Mosh", 2, "oq")
m1.yugurish()
