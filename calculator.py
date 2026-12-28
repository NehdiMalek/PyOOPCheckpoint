import math
# Calculator class
class Calculator:
    def __init__(self):
        self.operations = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
            "/": lambda a, b: a / b
        }
    # Add a new operation
    def add_operation(self, symbol, function):
        self.operations[symbol] = function
    # Perform calculation
    def calculate(self, num1, operator, num2):

        if not isinstance(num1, (int, float)) or not isinstance(num2, (int, float)):
            raise TypeError("Inputs must be numbers")

        if operator not in self.operations:
            raise ValueError("Invalid operator")

        if operator == "/" and num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero")

        return self.operations[operator](num1, num2)
# Advanced operations
def power(a, b):
    return a ** b

def square_root(a, b):
    return math.sqrt(a)

def logarithm(a, b):
    return math.log(a)


# Create calculator
calc = Calculator()
# Add advanced operations
calc.add_operation("**", power)
calc.add_operation("sqrt", square_root)
calc.add_operation("log", logarithm)

# Main program
while True:
    print("\nAvailable operations: +, -, *, /, **, sqrt, log")
    print("Type 'exit' to stop.")
    operator = input("Enter operator: ")
    if operator == "exit":
        print("Goodbye!")
        break
    try:
        num1 = float(input("Enter first number: "))

        if operator in ["sqrt", "log"]:
            num2 = 0
        else:
            num2 = float(input("Enter second number: "))

        result = calc.calculate(num1, operator, num2)

        print("Result:", result)

    except (ValueError, TypeError, ZeroDivisionError) as error:
        print("Error:", error)