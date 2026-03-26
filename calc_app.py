import math

def add(x,y):
    return x + y

def multiply(x,y):
    return x * y

def subtract(x,y):
    return x -y

def divide(x,y):
    if y == 0:
        return "Error: Cannot divide by zero"
    return x / y

print("\n===== CALCULATOR APP ====\n")
print("Choose what to action: ")
print("1. Perform a calculation")
print("2. View previous calculations\n")

main_choice = input("Enter your choice (1 or 2): ")

if main_choice == '1':
    print("\nChoose a calculation method: \n")
    print("Addition, Subtraction, Division, Multiplication\n")

    user_choice = input("Enter your choice: ")

    if user_choice in ("Addition", "Subtraction", "Division", "Multiplication"):
        try:
            num1 = float(input("\n Enter your first number: "))
            num2 = float(input("\n Enter your second number: "))

            if user_choice == "Addition":
                result = add(num1, num2)
                equation = f"{num1} + {num2} = {result}"
                print(f"\n{equation}")

            elif user_choice == "Subtraction":
                result = subtract(num1,num2)
                equation = f"{num1} - {num2} = {result}"
                print(f"\n{equation}")

            elif user_choice == "Multiplication":
                result = multiply(num1, num2)
                equation = f"{num1} * {num2} = {result}"
                print(f"\n{equation}")

            elif user_choice == "Division":
                result = divide(num1, num2)
                equation = f"{num1} / {num2} = {result}"
                print(f"\n{equation}")

        # Save the equation to file
            with open("equations.txt", "a") as file:
                file.write(equation + "\n")
            print("\nEquation saved to equations.txt")
        
        except ValueError:
            print("Invalid input. Please enter a valid number")

    else:
        print("Invalid choice. Please choose Addition, Subtraction, Division,"
        "or Multiplication.")

elif main_choice == "2":
    # View previous calculations
    try:
        with open("equations.txt", "r") as file:
            equations = file.read()
            if equations:
                print("\n===== PREVIOUS CALCULATIONS =====\n")
                print(equations)
            else:
                print("\nNo previous calculations found.")
    except FileNotFoundError:
        print("\nNo previous calculations exist yet. The file will be created" \
        "when you perform your first calculation.")