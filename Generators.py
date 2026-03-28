# Generators - Generator ek special function hota hai jo ek-ek karke values return karta hai

# 1. - Normal Function vs Generator
def numbers():
    return [1,2,3,4,5]
print(numbers())


# Generator Function                 # i = 1
def numbers():                       # yield 1  -  yield 1 return karta hai aur function pause ho jata hai.    output - 1 function ab yhi pa ruk gaya. 
    for i in range(1,6):             # second next - print(next(gen))  - Function pause wali line ke baad continue hota hai
        yield i                      # i = 2   - output - 2 function phir pause                 
gen = numbers()                      # Third next - print(next(gen)) 
print(next(gen))                     # i = 3
print(next(gen))
print(next(gen))                    # Output - 1 2 3


# Generator ko loop me use karna
def numbers():
    for i in range(1,6):
        yield i
for num in numbers():
    print(num)


# Generator Expression                # range(5) - numbers deta hai 0,1,2,3,4
gen = (x*x for x in range(5))         # x=0      x*x=0 ,  x=1  x*x=1 ,      x=2  x*x=4 , x=3  x*x=9 ,   x=4   x*x=16 
for i in gen:
    print(i)                          # Output -  0 1 4 9 16


# OOP me Generator ka use
class Numbers:
    def generate(self):
        for i in range(1,6):
            yield i
obj = Numbers()
for num in obj.generate():
    print(num)