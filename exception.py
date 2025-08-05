#number division with exception handling
try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = num1 / num2
    print("Result:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero.")

except ValueError:
    print("Error: Invalid input. Please enter numbers only.")
#converted to int
try:
    user = int(input("Enter a number: "))
except ValueError:
    print("Invalid Input.")
#keyerror
my_dict = {
        "name": "liam",
        "age":20,
    }
try:
    user = input("enter a key: ")
    value = my_dict[user]
    print("Value:", value)
except KeyError:
    print("Error: Key not found in the dictionary.")
#even number check
try:
    num = int(input("Enter a number: "))
    if num %2 != 0:
        raise ValueError("The number is not even.")
    print("The number is even.")
except ValueError as e:
    print("Error:", e)
#age check
try:
    age = int(input("enter your age:"))
    if age <0:
        raise ValueError("Age cannot be negative.")
    print("Your age is:", age)
except ValueError as e:
    print("Error:", e)
#arithmetic operation
try:
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    operation = input("Enter operation (+, -, *, /): ")

    if operation == '+':
        result = num1 + num2
    elif operation == '-':
        result = num1 - num2
    elif operation == '*':
        result = num1 * num2
    elif operation == '/':
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        result = num1 / num2
    else:
        raise ValueError("Invalid operator.")

    print("Result:", result)

except ValueError as ve:
    print("ValueError:", ve)

except ZeroDivisionError as ze:
    print("ZeroDivisionError:", ze)
