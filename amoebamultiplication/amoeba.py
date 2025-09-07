# amoeba.py

def fibonacci(number):
    """Return the Fibonacci number (amoeba size) for the given month"""
    if number == 1:
        return 0
    elif number == 2:
        return 1
    else:
        a, b = 0, 1
        for _ in range(3, number + 1):
            a, b = b, a + b
        return b


# Main program
if __name__ == "__main__":
    month = int(input("Enter the month as numeric value:\n"))

    if 1 <= month <= 12:
        size = fibonacci(month)
        print(f"The amoeba size is {size}")
    else:
        print("Invalid month")
