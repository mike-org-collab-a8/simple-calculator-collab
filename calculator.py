# A simple Python calculator

while True:
    print("\n1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")
    choice = int(input("Enter Choice: "))

    if choice == 5:
        break

    num1 = float(input("Enter operand #1: "))
    num2 = float(input("Enter operand #2: "))

    if choice == 1:
        # Addition: adds the two operands together
        print("Result:", num1 + num2)
    elif choice == 2:
        # Subtraction: subtracts the second operand from the first operand
        # Fixed: was previously using addition (num1 + num2), now correctly performs subtraction
        print("Result:", num1 - num2)
    elif choice == 3:
        # Multiplication: multiplies the two operands together
        print("Result:", num1 * num2)
    elif choice == 4:
        # Division: divides the first operand by the second operand
        print("Result:", num1 / num2)