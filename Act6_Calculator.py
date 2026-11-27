operations = 0

while True:
    print("Operations: +, -, *, / (type 'q' to quit)")
    op = input("Choose an operation: ").strip().lower()

    if op == "q":
        print("Bye!")
        break

    if op != "+" and op != "-" and op != "*" and op != "/":
        print("Unknown operation. Try again.")
        continue

    try:
        a = float(input("First number: "))
        b = float(input("Second number: "))

        if op == "+":
            res = a + b
        elif op == "-":
            res = a - b
        elif op == "*":
            res = a * b
        elif op == "/":
            res = a / b
    except ValueError:
        print("Error: you must enter a valid number.")
    except ZeroDivisionError:
        print("Error: you cannot divide by zero.")
    else:
        print("Result:", res)
    finally:
        operations += 1
        print("Operations:", operations)
