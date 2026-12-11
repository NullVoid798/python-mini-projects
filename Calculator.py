choice = "0"

while choice != "5":
    choice = input("        ==CALCULATOR==      \n1.Addition\n2.Subtraction\n3.Multiplication\n4.Division\n5.Exit")

    if choice == "1":
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        total = num1 + num2
        print("Answer =", total)

    elif choice == "2":
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        diff = num1 - num2
        print("Answer =", diff)

    elif choice == "3":
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        multiply = num1 * num2
        print("Answer =", multiply)

    elif choice == "4":
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        if num2 == 0:
            print("You cannot divide by zero, please enter a valid number")

        else:
            div = num1  / num2
            print("Answer =", div)

    else:
        print("Invalid choice. Please enter a number from 1 to 5.")