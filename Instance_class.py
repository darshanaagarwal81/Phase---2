#  Instance vs Class variables - Object Oriented Programming mein class variable aur instance variable dono ka istemaal class ke andar data store karane ke lie hota hai


# 1️⃣ Class Variable - Class Variable vo variable hota hai jo pure class ka liye common hota hai.
class Student:
    school_name = "ABC School"                                        # Class Variable
    def __init__(self, name):
        self.name = name                                              # Instance Variable
s1 = Student("Rahul")
s2 = Student("Anita")
print(s1.school_name)
print(s2.school_name)


# 2️⃣ Instance Variable - Instance Variable har object ka liye alag - alag hota hai.
class Student:
    def __init__(self, name, marks):
        self.name = name                                              # Instance Variable
        self.marks = marks                                            # Instance Variable
s1 = Student("Rahul", 80)
s2 = Student("Priya", 90)
print(s1.name, s1.marks)
print(s2.name, s2.marks)



 
 