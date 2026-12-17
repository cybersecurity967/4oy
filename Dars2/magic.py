# Magic methogs
class Kitob:
    # Klassdan Obyekt olinayotgan vaqtda ishga tushadi
    def __init__(self,nom,muallif,sahifa):
        print("Bu __init__ methodi")
        self.nom = nom
        self.muallif = muallif
        self.sahifa = sahifa

    # print() ichida obyektga murojat qilganda ishlaydi
    def __str__(self):
        return f"{self.nom} - {self.muallif} - {self.sahifa}"

    # len() funksiyasi ichiga obyekt berilsa ishlaydi
    def __len__(self):
        return self.sahifa

    # > (Katta)
    def __gt__(self, kitob):
        return self.sahifa > kitob.sahifa

k1 = Kitob("Sariq devni minib", "Xudoyberdi To'xtaboyev", 231)
k2 = Kitob("Ufq", "Said Ahmad", 686)
print(k1)
print(len(k1))
print(len(k2))
