# Basic Calculator Program
# This program performs arithmetic operations on two numbers based on user input

# Get first number input from user and convert to float
num1 = float(input("Enter first number: "))

# Get second number input from user and convert to float
num2 = float(input("Enter second number: "))

# Get mathematical operation input from user
operation = input("Enter operation (+, -, *, /): ")

# Perform addition if operation is '+'
if operation == '+':
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")

# Perform subtraction if operation is '-'
elif operation == '-':
    result = num1 - num2
    print(f"{num1} - {num2} = {result}")

# Perform multiplication if operation is '*'
elif operation == '*':
    result = num1 * num2
    print(f"{num1} * {num2} = {result}")

# Execute division operation if user inputs '/'
elif operation == '/':
    # Check for division by zero to prevent mathematical error
    if num2 == 0:
        print("\nError: Division by zero is not allowed!")
    else:
        result = num1 / num2
        print(f"\n{num1} / {num2} = {result}")

# Handle invalid operation input
else:
    print("Invalid operation. Please use +, -, *, or /")