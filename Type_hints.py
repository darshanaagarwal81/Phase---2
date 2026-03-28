# Type Hints - Type Hints Ka matlab aap aone code mai variables, functions ka parameters or return values ka data type phle sa bta deta hai.
# Isse code read karne easy hota hai, errors jaldi pakad mai aa jate hai.

# 1. - OOP (Class) Mai Type Hints
class Student:
    name: str
    age: int
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age
    def get_info(self) -> str:
        return f"{self.name} is {self.age} years old"        
        s1 = Student("Nikita", 17)
s1 = Student("Nikita", 17)
print(s1.get_info())


# 2.-  List, Tuple, Dict Type Hints
from typing import List, Tuple, Dict

numbers: List[int] = [1, 2, 3]
person: Tuple[str, int] = ("Rahul", 21)
data: Dict[str, int] = {"age": 21}
print(numbers)
print(person)
print(data)




