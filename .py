# Simple Calculator for Addition and Multiplication

# Take input from user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Perform operations
sum_result = num1 + num2
product_result = num1 * num2

# Display results
print("\nResults:")
print(f"Addition: {num1} + {num2} = {sum_result}")
print(f"Multiplication: {num1} * {num2} = {product_result}")