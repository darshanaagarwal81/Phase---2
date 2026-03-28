# Decorators - Decorators asa special functions hota hai jo kisi function ya method ka behaviour ko modify karte hai bina original code badla.

# 1️⃣ Basic Decorator Concept
def my_decorator(func):
    def wrapper():
        print("Function run hone se pehle")
        func()
        print("Function run hone ke baad")
    return wrapper
@my_decorator
def say_hello():
    print("Hello")
say_hello()


# 2️⃣ OOP mai Decorators
# 1. @classmethod
# 2. @staticmethod
# 3. @property


# 3️⃣ @classmethod
class Student:
    school = "ABC School"
    @classmethod
    def change_school(cls, name):
        cls.school = name
Student.change_school("XYZ School")
print(Student.school)


# 4️⃣ @staticmethod
class Math:
    @staticmethod
    def add(a, b):
        return a + b
print(Math.add(5, 3))


# 5️⃣ @property
class Student:
    def __init__(self, marks):
        self._marks = marks
    @property
    def marks(self):
        return self._marks
s = Student(90)
print(s.marks)


# 6️⃣ Real Life Example 
class Circle:
    def __init__(self, radius):
        self.radius = radius
    @property                                                      #  3.14 × 5 × 5 
    def area(self):                                                #   3.14*25
        return 3.14 * self.radius * self.radius                    #   78.5                                                                                                                                 
c = Circle(5)                                                       
print(c.area)                                              
                                                        


                                                                


