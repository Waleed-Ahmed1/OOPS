class father:

    father_name = "Azmat Mehmood"

    def __init__(self,house,car):
        self.house = house
        self.car = car

    def asset(self):
        print(f"Your Father Assets is : {self.house} {self.car}")

    
class son(father): # Child class inherit/get tha attributes and methods from the parent class (father) and also some new feature in the top and override the parent method (asset) if needed

    son_name = "Waleed Ahmed"

    def __init__(self,son_house,son_car,house,car,price):
        super().__init__(house,car)
        self.son_house = son_house
        self.son_car = son_car
        self.price = price

    def asset(self): # override the parent method (method overriding)
        print(f"Your Assets is : {self.son_house} {self.son_car} and also {self.house} {self.car} {self.price}")


obj1 = father("Budho","Mehran")
obj1.asset()


obj = son("B17","Elantra","Budho","Mehran",1000)
obj.asset() # overridden version
