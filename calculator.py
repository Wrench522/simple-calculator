def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero!"
    return a / b


def calculator():
    print("\n===== SIMPLE CALCULATOR =====")

    while True:
        print("\n1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Exit")

        choice = input("\nSelect operation (1-5): ")

        if choice == "5":
            print("Thank you for using the calculator!")
            break

        if choice not in ["1", "2", "3", "4"]:
            print("Invalid choice. Try again.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == "1":
                result = add(num1, num2)
                symbol = "+"

            elif choice == "2":
                result = subtract(num1, num2)
                symbol = "-"

            elif choice == "3":
                result = multiply(num1, num2)
                symbol = "*"

            else:
                result = divide(num1, num2)
                symbol = "/"

            if isinstance(result, str):
                print(result)
            else:
                print(f"Result: {num1} {symbol} {num2} = {result}")

        except ValueError:
            print("Invalid input! Please enter numbers.")


if __name__ == "__main__":
    calculator()
