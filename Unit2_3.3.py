try:
    number = int(input("Enter an integer: "))
    print(f"You entered: {number}")
except ValueError:
    print("That is not an integer number")
