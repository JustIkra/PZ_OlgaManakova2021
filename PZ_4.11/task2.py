n = input("Введите N: ")
while type(n) != int:
    try:
        n = int(n)
    except ValueError:
        print("Неправильно ввели!")
        n = input("Введите N: ")

k = 0
s = 1
while s <= n:
    k += 1
    s *= 3

print("K =", k)
