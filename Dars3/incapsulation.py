class Telephone:
    def __init__(self, name, storage, imei):
        self.name = name
        self.storage = storage
        self.imei = imei  

    def get_imei(self):
        return self.imei

    def set_imei(self, new_imei):
        self.imei = new_imei

    def info(self):
        print(f"{self.name} - {self.storage} (IMEI: {self.get_imei()})")

    def get_storege(self, tur="GB"):
        if tur == "MB":
            return f"{self.storage * 1024}"
        elif tur == "KB":
                    return f"{self.storage * 1024 * 1024}"
        elif tur == "B":
                    return f"{self.storage * 1024 * 1024 * 1024}"
        return f"{self.storage} GB"

    def set_storage(self, new):
        temp = new
        while temp > 1:
            temp = temp / 2
        if temp == 1.0:
            self.storage  = new
            print("Amount updated")
        else:
            print("There is no this kind of amount")
        


t1 = Telephone("Samsung A22", 512 , 12345678)

print(t1.get_imei())
t1.set_imei(87654321)
print(t1.get_imei())
t1.info()

print(t1.get_storege())
print(t1.get_storege(tur="MB"))
print(t1.get_storege(tur="KB"))
print(t1.get_storege(tur="B"))

t1.set_storage(128)
print(t1.get_storege())
