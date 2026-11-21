try:
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    result = num1 / num2
except ValueError:
    print("You must enter valid numbers.")
except ZeroDivisionError:
    print("You cannot divide by zero.")
else:
    print(f"Result: {result}")
finally:
    print("End of the operation")
