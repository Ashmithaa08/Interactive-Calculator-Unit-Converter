def calculator():
    print("\n===== BASIC CALCULATOR =====")

    while True:
        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            break
        except ValueError:
            print("Invalid input! Enter numbers only.")

    print("\n1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Result:", a + b)

    elif choice == "2":
        print("Result:", a - b)

    elif choice == "3":
        print("Result:", a * b)

    elif choice == "4":
        if b != 0:
            print("Result:", a / b)
        else:
            print("Error! Cannot divide by zero.")

    else:
        print("Invalid choice!")


def unit_converter():
    while True:
        print("\n===== UNIT CONVERTER =====")
        print("1. Kilometres to Miles")
        print("2. Celsius to Fahrenheit")
        print("3. Back to Main Menu")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                km = float(input("Enter kilometres: "))
                miles = km * 0.621371
                print("Miles:", miles)

            elif choice == "2":
                celsius = float(input("Enter Celsius: "))
                fahrenheit = (celsius * 9 / 5) + 32
                print("Fahrenheit:", fahrenheit)

            elif choice == "3":
                break

            else:
                print("Invalid choice!")

        except ValueError:
            print("Please enter a valid number!")


def currency_converter():
    print("\n===== CURRENCY CONVERTER =====")
    print("1. INR to USD")
    print("2. USD to INR")

    choice = input("Enter your choice: ")

    try:
        amount = float(input("Enter amount: "))
        rate = float(input("Enter current INR per USD exchange rate: "))

        if amount < 0 or rate <= 0:
            print("Invalid amount or exchange rate!")

        elif choice == "1":
            print("Converted USD:", amount / rate)

        elif choice == "2":
            print("Converted INR:", amount * rate)

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter valid numbers!")


# MAIN PROGRAM

while True:

    print("\n================================")
    print(" INTERACTIVE CALCULATOR")
    print("================================")

    print("1. Basic Calculator")
    print("2. Unit Converter")
    print("3. Currency Converter")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        calculator()

    elif choice == "2":
        unit_converter()

    elif choice == "3":
        currency_converter()

    elif choice == "4":
        print("Thank you for using the calculator!")
        break

    else:
        print("Invalid choice! Please try again.")