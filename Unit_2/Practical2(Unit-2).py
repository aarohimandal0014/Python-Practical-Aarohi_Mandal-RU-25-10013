# Question 2 (Fault-Tolerant Scientific Calculator & Logger - Functions, Standard Library & Exception Handling)
# Build a modular scientific calculator supporting arithmetic, power, square root, logarithm, and trigonometric operations using the math module. Implement comprehensive try-except-else-finally blocks handling ValueError, ZeroDivisionError, OverflowError, and a custom exception (e.g., NegativeSqrtError). Maintain an in-memory dictionary/list history of valid calculations and print an audit status in finally.

# Fault-Tolerant Scientific Calculator & Logger

import math

# Custom Exception
class NegativeSqrtError(Exception):
    pass


# In-Memory History
history = {}

# Calculator Function
def calculator():
    print("\n===== SCIENTIFIC CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. Cosine")
    print("10. Tangent")
    print("11. View History")
    print("12. Exit")

    choice = input("Enter your choice: ")

    if choice == "12":
        return False

    status = "FAILED"

    try:
        if choice == "11":
            print("\n===== CALCULATION HISTORY =====")
            if history:
                for key, value in history.items():
                    print(key, ":", value)
            else:
                print("No History Available")
            status = "SUCCESS"

        elif choice in ["1", "2", "3", "4", "5"]:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == "1":
                result = a + b
                operation = "Addition"

            elif choice == "2":
                result = a - b
                operation = "Subtraction"

            elif choice == "3":
                result = a * b
                operation = "Multiplication"

            elif choice == "4":
                result = a / b
                operation = "Division"

            elif choice == "5":
                result = a ** b
                operation = "Power"

            print("Result:", result)
            history[len(history) + 1] = (operation, result)

        elif choice == "6":
            a = float(input("Enter number: "))

            if a < 0:
                raise NegativeSqrtError("Square root of negative number is not allowed")

            result = math.sqrt(a)
            print("Square Root:", result)
            history[len(history) + 1] = ("Square Root", result)

        elif choice == "7":
            a = float(input("Enter number: "))

            result = math.log(a)
            print("Logarithm:", result)
            history[len(history) + 1] = ("Logarithm", result)

        elif choice in ["8", "9", "10"]:
            a = float(input("Enter angle in degrees: "))
            angle = math.radians(a)

            if choice == "8":
                result = math.sin(angle)
                operation = "Sine"

            elif choice == "9":
                result = math.cos(angle)
                operation = "Cosine"

            else:
                result = math.tan(angle)
                operation = "Tangent"

            print(operation, ":", result)
            history[len(history) + 1] = (operation, result)

        else:
            print("Invalid Choice!")
            return True

    # Exception Handling
    except ValueError:
        print("Error: Invalid Input!")

    except ZeroDivisionError:
        print("Error: Cannot Divide by Zero!")

    except OverflowError:
        print("Error: Number is Too Large!")

    except NegativeSqrtError as e:
        print("Custom Error:", e)

    except Exception as e:
        print("Error:", e)

    else:
        status = "SUCCESS"
        print("Calculation Completed Successfully!")

    finally:
        print("Audit Status:", status)
        print("Total Valid Calculations:", len(history))


# Main Menu
while True:
    if not calculator():
        print("Exiting Calculator!")
        break

# OUTPUT

# ===== SCIENTIFIC CALCULATOR =====
# 1. Addition
# 2. Subtraction
# 3. Multiplication
# 4. Division
# 5. Power
# 6. Square Root
# 7. Logarithm
# 8. Sine
# 9. Cosine
# 10. Tangent
# 11. View History
# 12. Exit
# Enter your choice: 1
# Enter first number: 34
# Enter second number: 45
# Result: 79.0
# Calculation Completed Successfully!
# Audit Status: SUCCESS
# Total Valid Calculations: 1
# Exiting Calculator!
