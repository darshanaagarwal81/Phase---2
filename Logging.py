# Logging - Logging ka matlab hum apne program mai hona wali activities, errors, warnings etc. ko record (log) karte hai.

# 1. Simple Logging Example 
import logging
logging.basicConfig(level=logging.INFO)
logging.debug("Debug message")
logging.info("Program started")
logging.warning("Something may be wrong")
logging.error("An error occurred")
logging.critical("Critical problem")


# 2. OOP Mai Logging Using Method
import logging
logging.basicConfig(level=logging.INFO)
class Calculator:
    def __init__(self):
        self.logger = logging.getLogger("Calculator")
    def add(self, a, b):
        self.logger.info("Addition function called")
        return a + b
    def divide(self, a, b):
        try:
            result = a / b
            self.logger.info("Division successful")
            return result
        except ZeroDivisionError:
            self.logger.error("Cannot divide by zero")
calc = Calculator()
print(calc.add(5,3))
print(calc.divide(10,0))


# 3. File Mai Logging Save Karne
import logging
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)






