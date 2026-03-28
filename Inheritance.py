# Inheritance - Inheritance Ka matlab hota hai ek class dusre class ka properties or methods ko inherit matlab la lena
# yhi parent class → child class ko apne features da deti hai. Isse code reuse hota hai baar - baar vhi code likhna nhi padte.


# - 1. Simple Example 
# Parent Class
class Animal:
    def speak(self):
        print("Animal makes a sound")
# Child Class
class Dog(Animal):
    def bark(self):
        print("Dog barks")
# Object
d = Dog()
d.speak()                                            # parent class method
d.bark()                                             # child class method


# - 2. Constructor Inheritance Example
class Person:
    def __init__(self, name):
        self.name = name
    def show(self):
        print("Name:", self.name)
class Student(Person):
    def study(self):
        print(self.name, "is studying")
s = Student("Rahul")
s.show()
s.study()





