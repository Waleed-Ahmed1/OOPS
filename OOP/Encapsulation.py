# Apply Encapsulation (Data Hiding and Data Bundling)
class Mebl:

    Bank_Name = "Meezan Bank Limited"

    def __init__(self,owner_name: str,pin: int): # Constructor is a Special method that runs automatically when object is created 
        self.owner_name = owner_name
        self.__balance = 100000  # set to private (__)
        self.__pin = pin

    def __debit(self):
        pin = int(input("Enter a pin : "))
        if pin == self.__pin:
            amount = int(input("How much amount you want to Debited : "))
            if amount <= self.__balance:
                self.__balance -= amount
                print(self.__balance)
                show = self.__balance if self.__balance > 0 else "Empty" # using ternary if else in one line
                print(f"Your Remaining Balance is {show} !")
            else:
                print("Your Balance is 0. Kindly Recharge !")
        else:
            print("Invalid pin ! Try Again Later ")

    def __Credited(self):
        amount = int(input("How much amount you want to Credit : "))
        if amount >= 0:   # Avoiding Negative credits
            self.__balance += amount
            print(f"Your Current Balance is {self.__balance} !")
        else:
            print("Error : Enter Valid Amount !")
    
    # Getter Method (when data is private used to read data)
    def __get_balance(self):
        print(f"Your Current Balance is {self.__balance}")

    def access(self):
        print(f"WellCome to {self.Bank_Name} !")
        
        exit = False
        while exit != True:
            user = int(input("\n1. Debit Amount \n2. Credit Amount \n3. Watch Balance \n4.Exit \nChoose :"))
            if user == 1:
                self.__debit()
            elif user == 2:
                self.__Credited()
            elif user == 3:
                self.__get_balance()
            elif user == 4:
                exit = True
            else:
                print("Invalid Option ")
        



obj = Mebl("Waleed Ahmed",987543)
obj.access()