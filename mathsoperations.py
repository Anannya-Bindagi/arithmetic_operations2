import sys
def calculate_operations(n1, n2):
    """Perform addition, subtraction, multiplication, and division of two numbers."""
    add = n1 + n2
    sub = n1 - n2
    mul = n1 * n2
    div = n1 / n2 if n2 != 0 else "undefined (division by zero)"
    return add, sub, mul, div

if __name__ == "__main__":
    print("=== Basic Arithmetic Operations ===")
    try:
        if len(sys.argv) == 3:
            # case 1: arguments passed (for Jenkins or CLI)
            n1 = float(sys.argv[1])
            n2 = float(sys.argv[2])
        else:
            # case 2: no arguments passed (for console use)
            n1 = float(input("Enter the first number: "))
            n2 = float(input("Enter the second number: "))

        print("\n=== Program Parameters ===")
        print("First number:", n1)
        print("Second number:", n2)

        add, sub, mul, div = calculate_operations(n1, n2)

        print(f"\nAddition of {n1} and {n2} = {add}")
        print(f"Subtraction of {n1} and {n2} = {sub}")
        print(f"Multiplication of {n1} and {n2} = {mul}")
        print(f"Division of {n1} and {n2} = {div}")

    except ValueError:
        print("Invalid input! Please enter numeric values.")
