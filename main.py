try:
    a = int(input())
    b = int(input())
    # Perform division safely and print the result rounded to 2 decimals
    print(round(a / b, 2))
except ValueError:
    print("invalid input")
except ZeroDivisionError:
    print("cannot divide by zero")