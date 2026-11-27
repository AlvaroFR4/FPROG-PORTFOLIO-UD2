while True:
    try:
        cpu = float(input("CPU usage: "))
        if not (0 <= cpu <= 100):
            raise ValueError("CPU usage must be between 0 and 100.")
        break
    except ValueError:
        print("Invalid value, try again")

print(f"CPU usage: {cpu}%")
