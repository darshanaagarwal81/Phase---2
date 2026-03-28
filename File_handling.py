# File Handling - File Handling ka matlab hai file ko (Open,read,write)update karne.

# 1. - File Handling Using OOP(Object Oriented Programming)
class FileManager:
    def write_file(self, text):
        file = open("data.txt", "w")
        file.write(text)
        file.close()

    def read_file(self):
        file = open("data.txt", "r")
        content = file.read()
        file.close()
        print(content)

obj = FileManager()
obj.write_file("Hello OOP in Python")
obj.read_file()


# 2. - Better Method (with with keyword)                          * file run karne ka baad automatic data.txt file create ho jaigi
class FileManager:
    def write_file(self, text):
        with open("data.txt", "w") as file:
            file.write(text)
    def read_file(self):
        with open("data.txt", "r") as file:
            print(file.read())
obj = FileManager()
obj.write_file("Learning Python OOP")
obj.read_file()








