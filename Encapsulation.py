# Encapsulation - Encapsulation ka matlab hai data (variables) aur methods (functions) ko ek hi class ke andar bundle karna, aur direct access ko control karna.
# Isse data safe rehta hai aur program organized hota hai. 


# 1️⃣ Basic Example (Without Encapsulation)
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
s1 = Student("Rahul", 85)
print(s1.marks)                                        # Direct access
s1.marks = -10                                         # galat value bhi set ho sakti hai


# 2️⃣ Encapsulation Example (Using Private Variables)
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks                           # private variable

    def get_marks(self):
        return self.__marks

    def set_marks(self, value):
        if value >= 0 and value <= 100:
            self.__marks = value
        else:
            print("Invalid Marks")

s1 = Student("Rahul", 85)

print(s1.get_marks())                                # Access using method

s1.set_marks(95)                                     # Set using method
print(s1.get_marks())

s1.set_marks(-10)

