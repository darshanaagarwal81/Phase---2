# Classes & Objects - OOP (Object Oriented Programming) 

# Object
class Car:
    brand = "Toyota"
    color = "Red"
car1 = Car()
print(car1.brand)
print(car1.color)


#  Init Method (Constructor)
class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color
car1 = Car("BMW", "Black")
car2 = Car("Audi", "White")
print(car1.brand, car1.color)
print(car2.brand, car2.color)


#  Methods (Class ke functions)
class Student:
    def __init__(self, name):
        self.name = name
    def greet(self):
        print("Hello", self.name)
s1 = Student("Rahul")
s1.greet()

