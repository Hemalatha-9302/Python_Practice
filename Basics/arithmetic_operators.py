a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))

# APPROACH - 1
# print(f"Addition of {a} and {b} is {a + b}")
# print(f"Subtraction of {a} and {b} is {a - b}")
# print(f"Multiplication of {a} and {b} is {a * b}")
# print(f"Division of {a} and {b} is {a / b}")
# print(f"Modulus of {a} and {b} is {a % b}")
# print(f"Floor Division of {a} and {b} is {a // b}")
# print(f"Exponentiation of {a} and {b} is {a ** b}")

# APPROACH - 2
# print(f"""
# Addition: {a + b}
# Subtraction: {a - b}
# Multiplication: {a * b}
# Division: {a / b}
# Modulus: {a % b}
# Floor Division: {a // b}
# Exponentiation: {a ** b}
# """)

# APPROACH - 3
addition = a + b
subtraction = a - b
multiplication = a * b
division = a / b
modulus = a % b
floor_division = a // b
exponentiation = a ** b

print(f"""
Addition: {addition}
Subtraction: {subtraction}
Multiplication: {multiplication}
Division: {division}
Modulus: {modulus}
Floor Division: {floor_division}
Exponentiation: {exponentiation}
""")


