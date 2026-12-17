from abc import ABC,abstractmethod

class Animal(ABC):
    @abstractmethod
    def ovoz(self):
        pass

    def yugurish(self):
        pass

class Cat (Animal):
    def ovoz(self):
        print("Miyov")

m1= Cat()
m1.ovoz()