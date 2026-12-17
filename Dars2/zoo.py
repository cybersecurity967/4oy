class Animal:
    def __init__(self, name, age, color):
        self.name = name
        self.age = age
        self.color = color

    def info(self):
        print(f"Name: {self.name} - Age: {self.age} - Color: {self.color}")

    def make_sound(self):
        print(f"{self.name} ovoz chiqarmoqda...")


class Dog(Animal):
    def make_sound(self):
        print(f"{self.name}: Vov-vov!")


class Cat(Animal):
    def make_sound(self):
        print(f"{self.name}: Miyov!")


class Lion(Animal):
    def make_sound(self):
        print(f"{self.name}: Roar!")


def mane_size():
    print()
dog1 = Dog("Bobik", 3, "Qora")
cat1 = Cat("Momiq", 2, "Oq")
lion1 = Lion("Simba", 5, "Sariq")

dog1.info()
dog1.make_sound()

cat1.info()
cat1.make_sound()

lion1.info()
lion1.make_sound()