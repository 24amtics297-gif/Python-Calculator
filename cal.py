import math

history = []

def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b

while True:
    print("\n===== SIMPLE CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Square Root")
    print("6. Show History")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice in ['1', '2', '3', '4']:
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input! Please enter numbers only.")
            continue

        if choice == '1':
            result = add(num1, num2)
            op = "+"
        elif choice == '2':
            result = sub(num1, num2)
            op = "-"
        elif choice == '3':
            result = mul(num1, num2)
            op = "*"
        else:
            result = div(num1, num2)
            op = "/"

        print("Result:", result)
        history.append(f"{num1} {op} {num2} = {result}")

    elif choice == '5':
        try:
            num = float(input("Enter number: "))
            result = math.sqrt(num)
            print("Result:", result)
            history.append(f"√{num} = {result}")
        except ValueError:
            print("Invalid input!")

    elif choice == '6':
        print("\n--- Calculation History ---")
        for item in history:
            print(item)

    elif choice == '7':
        print("Exiting calculator... Bye!")
        break

    else:
        print("Invalid choice! Try again.")