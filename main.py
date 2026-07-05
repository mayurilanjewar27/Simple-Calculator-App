from calculator import add, subtract, multiply, divide

def main():
    print("===== SIMPLE CALCULATOR =====")
    
    num1 = float(input("Enter First Number: "))
    num2 = float(input("Enter Second Number: "))

    print("\nChoose Operation")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Enter Choice: ")

    if choice == "1":
        print("Result =", add(num1, num2))

    elif choice == "2":
        print("Result =", subtract(num1, num2))

    elif choice == "3":
        print("Result =", multiply(num1, num2))

    elif choice == "4":
        print("Result =", divide(num1, num2))

    else:
        print("Invalid Choice")

if __name__ == "__main__":
    main()