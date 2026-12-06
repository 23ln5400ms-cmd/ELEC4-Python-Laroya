
# Name: Heart C. Laroya
# Section: IV-BSIT B
# Activity: P6 - Recursion Toolkit
# Date: December 6, 2026

# Base case: If n is 0 or 1, return 1.
# Recursive call: Multiply n by factorial of n - 1.
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# Base case: If n is 0, return 0; if n is 1, return 1.
# Recursive call: Add the previous two Fibonacci numbers.
def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: If n is 0, return 0.
# Recursive call: Add n to the sum of numbers from 1 to n - 1.
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# Base case: If the list is empty, return False.
# Recursive call: Search the remaining items in the list.
def search(items, target):
    if len(items) == 0:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


def main():
    print("===================================")
    print("       P6 - RECURSION TOOLKIT")
    print("       Name: Heart C. Laroya")
    print("       Section: IV-BSIT B")
    print("===================================")

    while True:
        print("\nChoose a function to run:")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum of Numbers")
        print("4. Recursive Search")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            try:
                n = int(input("Enter a non-negative number: "))
                if n < 0:
                    print("Please enter a non-negative number.")
                else:
                    print(f"Factorial of {n} is {factorial(n)}")
            except ValueError:
                print("Invalid input. Please enter a whole number.")

        elif choice == "2":
            try:
                n = int(input("Enter the number of Fibonacci terms: "))
                if n < 0:
                    print("Please enter a non-negative number.")
                else:
                    print(f"First {n} Fibonacci terms:")
                    for i in range(n):
                        print(fibonacci(i), end=" ")
                    print()
            except ValueError:
                print("Invalid input. Please enter a whole number.")

        elif choice == "3":
            try:
                n = int(input("Enter a non-negative number: "))
                if n < 0:
                    print("Please enter a non-negative number.")
                else:
                    print(f"Sum from 1 to {n} is {sum_numbers(n)}")
            except ValueError:
                print("Invalid input. Please enter a whole number.")

        elif choice == "4":
            try:
                numbers = input("Enter numbers separated by commas: ")
                items = [int(num.strip()) for num in numbers.split(",")]
                target = int(input("Enter the number to search for: "))

                if search(items, target):
                    print(f"{target} was found in the list.")
                else:
                    print(f"{target} was not found in the list.")
            except ValueError:
                print("Invalid input. Please enter whole numbers.")

        elif choice == "5":
            print("Thank you for using the Recursion Toolkit!")
            break

        else:
            print("Invalid choice. Please select from 1 to 5.")


if __name__ == "__main__":
    main()
