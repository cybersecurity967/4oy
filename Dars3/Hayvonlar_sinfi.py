class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def ovqatlanish(self):
        print(f"{self.name} Ovqatlanmoqda 🍽️")

    def uyqu(self):
        print(f"{self.name} Uxlayabdi 💤")

    def make_sound(self):
            print(f"{self.name} ovoz chiqarmoqda...")
    

class mushuk(Animal):
    pass


class IT(Animal):
     pass


class Cat(Animal):
    def make_sound(self):
        print(f"{self.name}: Miyov!")  


class Dog(Animal):
    def make_sound(self):
        print(f"{self.name}: Vov-vov!")


m1 = Cat("Mosh",2)
m1.ovqatlanish()
m1.uyqu()
m1.make_sound()

h1 = Dog("Bobik", 5)
h1.ovqatlanish()
h1.uyqu()
h1.make_sound()

