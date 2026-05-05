# python does not support compile time polymorphism (in which compiler decides by watching parameters to which method needs to call) same method -- diffrent parameters same class( rule)

# Run time polymorphism (method overriding (when child redefined the same method name as parent and compiler decide on run time which mthod need to be called)) same method -different class
class Waleed:
    def __init__(self):
        pass

    def calculate_area(self):
        print("Calculating Area")

class circle(Waleed):
    def calculate_area(self):
        print("Circle Area Calculated !")


obj = circle()
obj.calculate_area() # this child class override the parent method (run time polymorphism(also called method overriding)) compiler check during execution

obj1 = Waleed()
obj1.calculate_area()


