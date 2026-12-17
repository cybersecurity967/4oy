class Kvadrat:
    def __init__(self,a):
        self.a = a

    def perimetr(self):
        return 4 * self.a

    def yuza(self):
        return self.a ** 2


class TogriTortburchak:
    def __init__(self,a,b):
        self.a = a
        self.b = b

    def perimetr(self):
        return 2 * (self.a + self.b)

    def yuza(self):
        return self.a * self.b


k1 = Kvadrat(5)
t1 = TogriTortburchak(4,8)

print(k1.perimetr)
print(k1.yuza)

print(t1.perimetr)
print(t1.yuza)
        