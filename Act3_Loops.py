# Countdown
n = int(input("n: "))
while n >= 0:
    end = ", " if n > 0 else "\n"
    print(n, end=end)
    n -= 1

# Sum and average
total = 0
count = 0
num = float(input("Number (0 to stop): "))
while num != 0:
    total += num
    count += 1
    num = float(input("Number (0 to stop): "))

if count > 0:
    print("Sum:", total)
    print("Average:", total / count)
else:
    print("No numbers")

# Multiplication table
num = int(input("Table of: "))
for i in range(1, 11):
    print(num, "x", i, "=", num * i)

# Port validation
port = int(input("Port: "))
while port < 1 or port > 65535:
    port = int(input("Again (1-65535): "))
print("Valid port:", port)
