class Human:
    def __init__(self, name, age, salary, passport):
        self.name = name
        self.age = age
        self._salary = salary
        self.__passport = passport

    def get_passport(self):
        return self.__passport

    def set_passport(self,new):
        self.__passport= new


o1 = Human(
    "Abbos", 14, 5_000_000, "ABC1234567"
)

print(o1.get_passport)