# Context Managers - resource management ke liye use hota hai. Iska main kaam hai:
# ➡️ resource ko automatically open aur close karna (jaise file, database connection, lock, etc.).

# 1. - Custom Context Manager Example
class FileManager:
    def __enter__(self):
        print("File open ho rahi hai")
        return "File object"
    def __exit__(self, exc_type, exc_value, traceback):
        print("File close ho rahi hai")
with FileManager() as f:
    print("File use ho rahi hai:", f)


# 2. - Realistic Example
class Database:
    def __enter__(self):
        print("Database connected")
        return self
    def query(self):
        print("Query run ho rahi hai")
    def __exit__(self, exc_type, exc_value, traceback):
        print("Database disconnected")
with Database() as db:
    db.query()


# 3. - Exception Handling bhi karta hai
class Test:
    def __enter__(self):
        print("Start")
        return self
    def __exit__(self, exc_type, exc_value, traceback):
        print("Error:", exc_type)
        print("End")
with Test():
    x = 5 / 0

    