# Simple Unique Calculator Program
def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")

def get_operation():
    print("\nChoose operation:")
    print(" +  -> Addition")
    print(" -  -> Subtraction")
    print(" *  -> Multiplication")
    print(" /  -> Division")
    
    return input("Enter your choice: ").strip()

def calculator():
    print("=== Smart Mini Calculator ===")
    
    num1 = get_number("Enter first number: ")
    num2 = get_number("Enter second number: ")
    op = get_operation()

    operations = {
        '+': lambda a, b: a + b,
        '-': lambda a, b: a - b,
        '*': lambda a, b: a * b,
        '/': lambda a, b: "Error! Division by zero." if b == 0 else a / b
    }

    result = operations.get(op, None)

    if result:
        output = result(num1, num2)
        print(f"\nResult: {output}")
    else:
        print("\nInvalid operation selected!")
calculator()