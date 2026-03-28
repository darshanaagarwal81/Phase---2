# Polymorphism - Polymorphism ka matlab hota hai ek he method/function ka alag - alag tarika sa kaam karne.

# 1️⃣ Function Polymorphism
print(len("Hello"))                                               # string
print(len([1,2,3,4]))                                             # list
print(len((1,2,3)))                                               # tuple


# 2️⃣ Operator Overloading
print(5 + 3)                                                       # addition
print("Hello " + "World")                                          # strings join



# 3️⃣ Method Overriding (Inheritance Mai)
class Animal:
    def sound(self):
        print("Animal makes a sound")
class Dog(Animal):
    def sound(self):
        print("Dog barks")
class Cat(Animal):
    def sound(self):
        print("Cat meows")
a = Animal()
d = Dog()
c = Cat()
a.sound()
d.sound()
c.sound()


