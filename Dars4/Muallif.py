class Muallif:
    def __init__(self, ism, familiya):
        self.ism = ism
        self.familiya = familiya

    def toliq_ism(self):
        print(f"Muallif: {self.ism} {self.familiya}")


class Kitob:
    def __init__(self, sarlavha, yil, muallif):
        self.sarlavha = sarlavha
        self.yil = yil
        self.muallif = muallif

    def info(self):
        print(f"Kitob: '{self.sarlavha}', Yili: {self.yil}, Muallif: {self.muallif.ism} {self.muallif.familiya}")


m1 = Muallif("Abdulla", "Qodiriy")
m1.toliq_ism()

k1 = Kitob("O'tkan kunlar", 1926, m1)
k1.info()
