
# Simple Calculator

try:
    # Get two numbers from the user
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))

    # Display arithmetic operations
    print("\nSelect an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    # Get the user's choice
    choice = input("Enter your choice (1-4): ")

    # Perform the selected operation
    if choice == "1":
        result = num1 + num2
        print("Result:", result)

    elif choice == "2":
        result = num1 - num2
        print("Result:", result)

    elif choice == "3":
        result = num1 * num2
        print("Result:", result)

    elif choice == "4":
        # Check for division by zero
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero!")
        result = num1 / num2
        print("Result:", result)

    else:
        print("Invalid choice! Please select 1 to 4.")

# Handle invalid number inputs and division errors
except ValueError:
    print("Error: Please enter valid numbers.")

except ZeroDivisionError as e:
    print("Error:", e)
