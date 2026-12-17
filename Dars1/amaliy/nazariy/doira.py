class Doira:
    def __init__(self,  aylana_radiusi):
        self.radiusi = aylana_radiusi

    def malumot(self):
        print(3.14 * (self.radiusi * self.radiusi))


t1 = Doira(aylana_radiusi=4)

t1.malumot()
