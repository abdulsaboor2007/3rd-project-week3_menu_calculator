

print("===== MENU-DRIVEN CALCULATOR =====")

while True:

    print("\nChoose an operation:")
    print("+ Addition")
    print("- Subtraction")
    print("* Multiplication")
    print("/ Division")
    print("0 Exit")

    choice = input("Enter your choice: ")

    # Exit
    if choice == "0":
        print("Calculator closed.")
        break

    # Take two numbers
    number1 = float(input("Enter first number: "))
    number2 = float(input("Enter second number: "))

    # Addition
    if choice == "+":
        answer = number1 + number2
        print("Answer:", answer)

    # Subtraction
    elif choice == "-":
        answer = number1 - number2
        print("Answer:", answer)

    # Multiplication
    elif choice == "*":
        answer = number1 * number2
        print("Answer:", answer)

    # Division
    elif choice == "/":
        if number2 == 0:
            print("Division by zero is not possible.")
        else:
            answer = number1 / number2
            print("Answer:", answer)

    # Wrong choice
    else:
        print("Invalid choice. Please select +, -, *, /, or 0.")