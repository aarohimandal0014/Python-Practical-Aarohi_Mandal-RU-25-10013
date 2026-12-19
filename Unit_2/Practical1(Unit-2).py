# Question 1 ( Functional Data Pipeline & Recursive Toolkit - Functions, Scope, Lambda, Map/Filter & Recursion)
# Create a menu-driven utility featuring: (a) recursive functions for Fibonacci sequence, factorial, and recursive list sum/binary search, (b) function demonstrations of default arguments, keyword arguments, and local vs. global scope tracking total operations executed, and (c) a data-transformation pipeline using lambda, filter(), and map() to clean negative numbers, extract events, and compute discounted/squared values on a user-supplied list.

# Functional Data Pipeline & Recursive Toolkit

# Global Variable
total_operations = 0

# Recursive Fibonacci
def fibonacci(n):
    global total_operations
    total_operations += 1

    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)


# Recursive Factorial
def factorial(n):
    global total_operations
    total_operations += 1

    if n <= 1:
        return 1
    return n * factorial(n-1)


# Recursive List Sum
def list_sum(lst):
    global total_operations
    total_operations += 1

    if len(lst) == 0:
        return 0
    return lst[0] + list_sum(lst[1:])


# Default and Keyword Arguments
def greet(name, message="Welcome"):
    global total_operations
    total_operations += 1
    print(message, name)


# Local and Global Scope
def show_scope():
    local_value = 100
    print("Local Variable:", local_value)
    print("Global Operations:", total_operations)


# Main Menu
while True:
    print("\n===== FUNCTIONAL DATA PIPELINE =====")
    print("1. Fibonacci Sequence")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Function Arguments and Scope")
    print("5. Data Transformation Pipeline")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if not choice.isdigit():
        print("Invalid Choice!")
        continue

    choice = int(choice)

    if choice == 1:
        n = int(input("Enter number of terms: "))

        if n < 0:
            print("Enter a non-negative number!")
            continue

        print("Fibonacci Sequence:")
        for i in range(n):
            print(fibonacci(i), end=" ")
        print()

    elif choice == 2:
        n = int(input("Enter a number: "))

        if n < 0:
            print("Enter a non-negative number!")
            continue

        print("Factorial:", factorial(n))

    elif choice == 3:
        lst = list(map(int, input("Enter list elements: ").split()))
        print("List:", lst)
        print("Recursive Sum:", list_sum(lst))

    elif choice == 4:
        name = input("Enter your name: ")

        # Default Argument
        greet(name)

        # Keyword Argument
        greet(message="Hello", name=name)

        # Local and Global Scope
        show_scope()

    elif choice == 5:
        lst = list(map(int, input("Enter list elements: ").split()))

        # Remove Negative Numbers
        clean = list(filter(lambda x: x >= 0, lst))
        print("Cleaned List:", clean)

        # Extract Even Numbers
        evens = list(filter(lambda x: x % 2 == 0, clean))
        print("Even Numbers:", evens)

        # Extract Events
        events = list(filter(lambda x: x % 2 != 0, clean))
        print("Odd Numbers:", events)

        # Discounted Values
        discounted = list(map(lambda x: x * 0.90, clean))
        print("Discounted Values:", discounted)

        # Squared Values
        squared = list(map(lambda x: x ** 2, clean))
        print("Squared Values:", squared)

    elif choice == 6:
        print("Total Operations:", total_operations)
        print("Exiting Program!")
        break

    else:
        print("Invalid Choice!")
        continue

# OUTPUT

# ===== FUNCTIONAL DATA PIPELINE =====
# 1. Fibonacci Sequence
# 2. Factorial
# 3. Recursive List Sum
# 4. Function Arguments and Scope
# 5. Data Transformation Pipeline
# 6. Exit
# Enter your choice: 2
# Enter a number: 12
# Factorial: 479001600
