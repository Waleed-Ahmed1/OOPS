from abc import ABC,abstractmethod

class Car(ABC):

    def __init__(self,name,owner_name):
        self.name = name
        self.owner_name = owner_name

    @abstractmethod
    def basic_info(self):
        pass

    @abstractmethod
    def imp_info(self):
        pass


class Elantra(Car):

    def __init__(self,car_name,price,name,owner_name):
        super().__init__(name,owner_name)
        self.car_name = car_name
        self.price = price
    
    def basic_info(self):
        print(f"WellCome {self.owner_name} to {self.name}")
        print(f"{self.car_name} price is {self.price}")

    def imp_info(self):
        print("This is very important Info")


obj = Elantra("Elantra","1 Crore","BMW","Waleed Ahmed")
obj.basic_info()
obj.imp_info()
