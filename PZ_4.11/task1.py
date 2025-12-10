n = input("Введите N: ")
while type(n) != int:
    try:
        n = int(n)
    except ValueError:
        print("Неправильно ввели!")
        n = input("Введите N: ")

p = 1.0
m = 1.0
i = 1
while i <= n:
    m += 0.1
    p *= m
    i += 1

print("Произведение:", p)
