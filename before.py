a = int(input("Enter first integer: "))
b = int(input("Enter second integer: "))

choice = int(input("Enter your choice (1.Addition 2.Subtraction 3.Multiplication 4.Division): "))

if choice == 1:
    print("Addition =", a + b)

elif choice == 2:
    print("Subtraction =", a - b)

elif choice == 3:
    print("Multiplication =", a * b)

elif choice == 4:
    if b == 0:
        print("Error: Cannot divide by zero")
    else:
        print("Division =", a / b)

else:
    print("Error: Invalid choice        aa")