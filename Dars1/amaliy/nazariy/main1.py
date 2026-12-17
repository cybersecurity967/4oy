# OOP - Object Orinted Programming
# Obyektga yonaltirilgan dasturlash

# Class - Shablon
# Object - shablon asosida tayyorlangan narsa
# Attribute - class ichidagi o'garuvchi (Xususiyatla)
# Method - Class ichidagi funksiya (Harakatlar)

class Odam:
    ism = ""
    familiya = ""
    yosh = 0
 
    def malumot(self):
        print(self.ism, self.familiya , self.yosh)

o1 = Odam()

o1.ism = "Ali"
o1.familiya = "Valiyev"
o1.yosh = 20
# print (o1.ism , o1.familiya,o1.yosh)
