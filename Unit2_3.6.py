cpu = float(input("CPU usage: "))

if not (0 <= cpu <= 100):
    raise ValueError("CPU usage must be between 0 and 100.")

print(f"CPU usage: {cpu}%")
