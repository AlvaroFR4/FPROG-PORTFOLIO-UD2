USER = "admin"
PASSWORD = "asir2026"
tries = 3
ok = False

while tries > 0:
    u = input("User: ")
    p = input("Password: ")
    if u == USER and p == PASSWORD:
        print("Access granted")
        ok = True
        break
    tries -= 1
    print("Wrong. Tries left:", tries)
else:
    print("Account locked")

if ok:
    while True:
        print("== ADMIN CONSOLE ==")
        print("1) Port 2) Password 3) Backup q) Quit")
        option = input("> ")

        match option:
            case "1":
                try:
                    port = int(input("Port: "))
                except ValueError:
                    print("Not a valid number")
                    continue

                if 0 <= port <= 1023:
                    print(port, "is a WELL-KNOWN port")
                elif 1024 <= port <= 49151:
                    print(port, "is a REGISTERED port")
                elif 49152 <= port <= 65535:
                    print(port, "is a DYNAMIC port")
                else:
                    print("Invalid port")

            case "2":
                pwd = input("Password to check: ")
                digit = False
                upper = False

                for c in pwd:
                    if c.isdigit():
                        digit = True
                    if c.isupper():
                        upper = True

                if len(pwd) >= 8 and digit and upper:
                    print("Password OK")
                else:
                    print("Weak password (needs 8+ chars, 1 digit and 1 uppercase)")

            case "3":
                try:
                    n = int(input("Countdown from: "))
                except ValueError:
                    print("Not a valid number")
                    continue

                if n <= 0:
                    print("Must be greater than 0")
                else:
                    for i in range(n, 0, -1):
                        print(i)
                    print("Backup done")

            case "q":
                print("Bye")
                break

            case _:
                print("Unknown option")
