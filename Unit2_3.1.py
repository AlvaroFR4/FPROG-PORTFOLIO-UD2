for n in range(1, 51):
    if n > 20 and n % 17 == 0:
        break
    if n % 3 == 0:
        continue
    print(n)
