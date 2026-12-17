class BankAccount:
    def __init__(self, owner: str, card_number: str, pin: str, balance: float = 0.0):
        self.owner = owner
        self.card_number = card_number
        self.__pin = str(pin)
        self.__balance = max(0.0, float(balance))

    def show_info(self) -> None:
        print(f"Mijoz: {self.owner} | Karta raqami: {self.card_number}")

    def check_balance(self, pin: str) -> float | None:
        if str(pin) != self.__pin:
            print("❌ Noto'g'ri PIN kod!")
            return None
        print(f"💰 Joriy balans: {self.__balance:,.2f} so'm")
        return self.__balance

    def deposit(self, amount: float) -> bool:
        if amount <= 0:
            print("❌ Qo'shiladigan summa 0 dan katta bo'lishi kerak!")
            return False
        self.__balance += amount
        print(f"✅ Hisobga {amount:,.2f} so'm qo'shildi. Yangi balans: {self.__balance:,.2f} so'm")
        return True

    def withdraw(self, amount: float, pin: str) -> bool:
        if str(pin) != self.__pin:
            print("❌ Noto'g'ri PIN kod!")
            return False
        if amount <= 0:
            print("❌ Yechiladigan summa 0 dan katta bo'lishi kerak!")
            return False
        if amount > self.__balance:
            print("❌ Hisobda mablag' yetarli emas!")
            return False
        self.__balance -= amount
        print(f"✅ {amount:,.2f} so'm yechildi. Qolgan balans: {self.__balance:,.2f} so‘m")
        return True

    def change_pin(self, old_pin: str, new_pin: str) -> bool:
        if str(old_pin) != self.__pin:
            print("❌ Eski PIN kod noto'g'ri!")
            return False
        new_pin_str = str(new_pin)
        if not (new_pin_str.isdigit() and len(new_pin_str) == 4):
            print("❌ Yangi PIN kod 4 ta raqamdan iborat bo'lishi kerak!")
            return False
        self.__pin = new_pin_str
        print("✅ PIN kod muvaffaqiyatli o'zgartirildi!")
        return True