# DRY - Don't Repeat Yourself
class Telephone:
    def __init__(self,model,rang,narx,yil=2026):
        self.model = model
        self.narx = narx
        self.rang = rang 
        self.yil = yil

    def malumot(self):
        print(self.model, self.rang, self.narx, self.yil)
    
t1 = Telephone(model="Iphone 14", rang="Grey",narx=600)
t2 = Telephone("Samsung S20", "White",250,2020)

t1.malumot()
t2.malumot()

