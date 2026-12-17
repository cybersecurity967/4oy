class BankAccount:
    def __init__(self,owner, card_number,pin , balance):
        self.owner = owner
        self.card_number = card_number
        self.__pin = pin
        self.__balance = balance

    def show_info(self):
        print (f"{self.owner} - {self.card_number}")

    def check_balance(self , pin, balence):
        self.__pin = pin
        self.__balance = balence
        if pin == self.__pin:
            print(balence)

    def deposit(self, amount):
        self.__balance = amount
        if self.__balance < 0:
            print("You need to charge your Bank Account!")
        else:
            return self.__balance

    def withdraw(self,amount, pin):

        if self.__pin == pin:
            print("Your Pin Code correct!")
        else:
            print("Your password is incorrect you have 3 attempt left")

        if self.__balance == amount:
            print("Here is your money")
        else:
            print("Your balance not enough to withdraw")

        
account = BankAccount(
    "Ali",
    "8600 1234 5678 9012",
    1234,
    500000)
account.show_info()
account.check_balance(1234,22_000_000)

        
