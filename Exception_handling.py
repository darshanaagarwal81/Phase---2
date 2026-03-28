# Exception handling - Exception Handling ka use program me aane wali errors (exceptions) ko handle karne ke liye hota hai, taaki program crash na ho aur smoothly chale.

# 1.Try - except ka use
try:
    a = 10
    b = 0
    print(a/b)
except ZeroDivisionError:
    print("Zero se divide nahi kar sakte")


# 2. OOP me Exception Handling (Class ke andar)
class Calculator:
    def divide(self, a, b):
        try:
            result = a / b
            print("Result:", result)
        except ZeroDivisionError:
            print("Error: 0 se divide nahi kar sakte")
calc = Calculator()
calc.divide(10, 2)
calc.divide(10, 0) 


# Finally Block
try:
    x = 5/0
except ZeroDivisionError:
    print("Error aaya")
finally:
    print("Program finish")


# Custom Exception (OOP ka powerful feature)
class AgeError(Exception):
    pass
age = -5
if age < 0:
    raise AgeError("Age negative nahi ho sakti")



 


    