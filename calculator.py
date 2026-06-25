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


def add_numbers(*args):

  if not args:
    print("no numbers provided for addition")
    return

  return(sum(args))

def subtract_numbers(*args):
  if not args:
    print("no numbers provided for subtraction")
    return
  result = args[0]
  for num in args[1:]:
      result = result - num
  return result

def multiply_numbers(*args):
    if not args:
        print("No numbers are provided for multiplication.")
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
          print("cannot devide by zero")
          return


         result = result / num


    return result

def modulus_numbers(*args):
    if not args:
        print("No numbers provided for modulus.")
        return
    if len(args) < 2:
       print("Need atleast 2 numbers for modulus function")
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
      print("No numbers provided for powers.")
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
    for num_to_divide_by in args[1:]:
        if num_to_divide_by == 0:
            print("Cannot divide by zero.")
            return

        result = result // num_to_divide_by
    return result

import math

def square_root(number):
  if number < 0:
     print("Cannot calculate the square root of a negitive number")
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



    choice = input("Enter your operation: ")

    if choice == "9":
       print("Calculator closed.")
       break

    numbers = input("Enter numbers seperated by spaces: ")
    numbers = list(map(float, numbers.split()))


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
        print(floor_division(*numbers)) # Corrected function name

    elif choice == "8":
        print(square_root(numbers[0]))

    else:
        print("Invalid choice.")


    input("\nPress Enter to calculate again...")    



