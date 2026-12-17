class Muallif:
    def __init__(self, ism, familiya):
        self.ism = ism
        self.familiya = familiya


class Kitob:
    def __init__(self, sarlavha, yil, muallif):
        self.sarlavha = sarlavha
        self.yil = yil
        self.muallif = muallif

    def info(self):
        print(f"Kitob: '{self.sarlavha}', Yili: {self.yil}, Muallif: {self.muallif.ism} {self.muallif.familiya}")


m1 = Muallif("Abdulla", "Qodiriy")
m2 = Muallif("Avdulhamid", "Cho'lpon")

k1 = Kitob("O'tkan kunlar", 1926, m1)
k2 = Kitob("Kecha va Kunduz",1936,m2)
k3 = Kitob("Baxtsiz kuyov",1915,m1)

k1.info()
k2.info()
k3.info()
