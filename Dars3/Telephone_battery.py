class Telefon:
    def __init__(self, model, zaryad):
        self.model = model
        self.__zaryad = zaryad

    def zaryadlash(self, miqdor):
        self.__zaryad = min(self.__zaryad + miqdor, 100)

    def ishlatish(self,miqdor):
        self.__zaryad = max(self.__zaryad - miqdor, 0)

    def get_zaryad(self):
        return self.__zaryad

t1 = Telefon("Iphone 14", 60)
print(t1.get_zaryad())

t1.zaryadlash(20)
print(t1.get_zaryad())
    
t1.zaryadlash(50)
print(t1.get_zaryad())