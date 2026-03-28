# Magic Methods - Magic Methods (jinhe Dunder methods bhi kehte hain, kyunki unke naam ke aage-peeche __ double underscore hota hai) 
# special methods hote hain jo Python automatically call karta hai jab aap kisi object par specific operation karte ho. ✨


# 1. __init__() – Constructor
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
s1 = Student("Rahul", 20)
print(s1.name)
print(s1.age)


# 2. __str__() – String Representation
class Student:
    def __init__(self, name):
        self.name = name
    def __str__(self):
        return f"Student name is {self.name}"
s1 = Student("Aman")
print(s1)


# 3. __add__() – + operator ko control karta hai
class Number:
    def __init__(self, value):
        self.value = value
    def __add__(self, other):
        return self.value + other.value
n1 = Number(10)
n2 = Number(20)
print(n1 + n2)


# 3️⃣ Kuch Important Magic Methods List

# Method                       Use  

#__init__                  Constructor

#__str__                   Object ko print karna

#__len__                   len() function

#__add__                   + operator

#__sub__                    - operator

#__eq__                     == comparison

#__lt__                     < comparison


