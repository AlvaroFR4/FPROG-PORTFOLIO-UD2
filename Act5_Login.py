USER = "admin"
PASSWORD = "asir2026"
tries = 3

while tries > 0:
    user = input("User: ")
    pwd = input("Password: ")

    if user == "" or pwd == "":
        print("Empty input")
        continue

    if user == USER and pwd == PASSWORD:
        print("Access granted")
        break

    tries -= 1
    print("Wrong login. Tries left:", tries)
else:
    print("Account locked")
