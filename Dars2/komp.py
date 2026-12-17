class Qurilma:
    def __init__(self, model, xotira, narx,):
        self.model = model
        self.xotira = xotira
        self.narx = narx
        self.ram = 6


    def zaryadlash(self):
        print(f"{self.model} - zaryadlanmoqda 🔋")

    def yangilash(self):
        print(f"{self.model} - yangilanishlar yuklanmoqda... 🔄")

    def rasm_olish(self):
        print(f"{self.model} - Rasm olish")


class Phone(Qurilma):
    ram = 16


    def call(self, nomer):
        print(f"{self.model}: {nomer} qo'ng'iroq qilinmoqda")

    def rasm_olish(self):
        print(f"{self.model} - Kameradan rasmga olinmoqda...")


class PC(Qurilma):
    pass


t1 = Phone("Samsung S21", 256, 300)
k1 = PC("MacBook", 512, 1200)

t1.yangilash()
t1.call("+998-94-234-88-88")
k1.yangilash()
t1.rasm_olish()
k1.rasm_olish()
print(t1.ram)