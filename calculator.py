"""
Python Calculator
A command-line calculator built using Python.
Supports:
- Addition
- Subtraction
- Multiplication
- Division
- Power
- Modulus
- Floor Division
- Square Root
"""
import math


def add_numbers(*args):
    if not args:
        print("No numbers provided for addition.")
        return
    return sum(args)


def subtract_numbers(*args):
    if not args:
        print("No numbers provided for subtraction.")
        return
    result = args[0]
    for num in args[1:]:
        result = result - num
    return result


def multiply_numbers(*args):
    if not args:
        print("No numbers provided for multiplication.")
        return
    result = 1
    for num in args:
        result = result * num
    return result


def divide_numbers(*args):
    if not args:
        print("No numbers provided for division.")
        return
    result = args[0]
    for num in args[1:]:
        if num == 0:
            print("Cannot divide by zero.")
            return
        result = result / num
    return result


def modulus_numbers(*args):
    if not args:
        print("No numbers provided for modulus.")
        return
    if len(args) < 2:
        print("Need at least 2 numbers for modulus.")
        return
    result = args[0]
    for num in args[1:]:
        if num == 0:
            print("Cannot perform modulus by zero.")
            return
        result = result % num
    return result


def power_numbers(*args):
    if not args:
        print("No numbers provided for power.")
        return
    result = args[0]
    for num in args[1:]:
        result = result ** num
    return result


def floor_division(*args):
    if not args:
        print("No numbers provided for floor division.")
        return
    if len(args) == 1:
        return args[0]
    result = args[0]
    for num in args[1:]:
        if num == 0:
            print("Cannot divide by zero.")
            return
        result = result // num
    return result


def square_root(number):
    if number < 0:
        print("Cannot calculate the square root of a negative number.")
        return
    return math.sqrt(number)


while True:
    print("=====================")
    print("      CALCULATOR     ")
    print("=====================")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Power (**)")
    print("6. Modulus (%)")
    print("7. Floor Division (//)")
    print("8. Square Root (√)")
    print("9. Exit")
    print("=====================")

    choice = input("Enter your operation: ").strip()

    if choice == "9":
        print("Calculator closed.")
        break

    if choice not in {"1", "2", "3", "4", "5", "6", "7", "8"}:
        print("Invalid choice. Please enter a number from 1 to 9.")
        input("\nPress Enter to continue...")
        continue

    try:
        numbers_input = input("Enter numbers separated by spaces: ")
        numbers = list(map(float, numbers_input.split()))
    except ValueError:
        print("Invalid input. Please enter valid numbers.")
        input("\nPress Enter to continue...")
        continue

    if not numbers:
        print("No numbers entered.")
        input("\nPress Enter to continue...")
        continue

    if choice == "1":
        print(add_numbers(*numbers))
    elif choice == "2":
        print(subtract_numbers(*numbers))
    elif choice == "3":
        print(multiply_numbers(*numbers))
    elif choice == "4":
        print(divide_numbers(*numbers))
    elif choice == "5":
        print(power_numbers(*numbers))
    elif choice == "6":
        print(modulus_numbers(*numbers))
    elif choice == "7":
        print(floor_division(*numbers))
    elif choice == "8":
        print(square_root(numbers[0]))

    input("\nPress Enter to calculate again...")
