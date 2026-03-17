# Ask for tow numbers
# Ask the user to chose an operation
# Perform the calculation
# Show the result

userInput_1 = float(input("Enter the first number: "))
userInput_2 = float(input("Enter the second number: "))

def calculate(x, y, z):
    match z:
        case 1:
            return print(x + y)
        case 2:
            return print(x - y)
        case 3:
            return print(x * y)
        case 4:
            return print(x / y)

def menu():
    print("1. addtion")
    print("2. subtraction")
    print("3. multiplication")
    print("4. division")

    i = int(input("Now select an operation: "))

    if isinstance(i, int):
        calculate(userInput_1, userInput_2, i)
    else:
        print("invalid input")


x = "y"

while x == "y":
    
    menu()

    x = input("Would you want to try again? (y/n) ")