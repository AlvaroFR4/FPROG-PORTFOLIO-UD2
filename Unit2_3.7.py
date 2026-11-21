largest = None
smallest = None

while True:
    user_input = input('Enter an integer (or the word "end" to finish): ').strip()
    if user_input.lower() == "end":
        break

    try:
        num = int(user_input)
    except ValueError:
        print("Invalid input, ignored.")
        continue

    if largest is None or num > largest:
        largest = num
    if smallest is None or num < smallest:
        smallest = num

if largest is not None:
    print(f"Largest: {largest}")
    print(f"Smallest: {smallest}")
else:
    print("No numbers were entered.")
