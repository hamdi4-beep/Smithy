class Calculator:
    def evaluate_expression(self, expression):
        try:
            return eval(expression)
        except ZeroDivisionError:
            return "Error: Cannot divide by zero"
        except Exception as e:
            return f"Error: {str(e)}"

# Example usage:
calc = Calculator()

print("Welcome to my basic calculator!")
print("Give me something to solve or type 'escape' to exit.")

while True:
    expression = input("Expression: ")

    if expression.lower() == 'escape':
        print("Thank you for using my basic calculator. Goodbye!")
        break

    result = calc.evaluate_expression(expression)
    print("Result:", result)