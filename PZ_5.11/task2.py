def SortInc3(a, b, c):
    if a > b:
        a, b = b, a
    if b > c:
        b, c = c, b
    if a > b:
        a, b = b, a
    return a, b, c


a1 = input("Введите A1: ")
while type(a1) != float:
    try:
        a1 = float(a1)
    except ValueError:
        print("Неправильно ввели!")
        a1 = input("Введите A1: ")

b1 = input("Введите B1: ")
while type(b1) != float:
    try:
        b1 = float(b1)
    except ValueError:
        print("Неправильно ввели!")
        b1 = input("Введите B1: ")

c1 = input("Введите C1: ")
while type(c1) != float:
    try:
        c1 = float(c1)
    except ValueError:
        print("Неправильно ввели!")
        c1 = input("Введите C1: ")

a2 = input("Введите A2: ")
while type(a2) != float:
    try:
        a2 = float(a2)
    except ValueError:
        print("Неправильно ввели!")
        a2 = input("Введите A2: ")

b2 = input("Введите B2: ")
while type(b2) != float:
    try:
        b2 = float(b2)
    except ValueError:
        print("Неправильно ввели!")
        b2 = input("Введите B2: ")

c2 = input("Введите C2: ")
while type(c2) != float:
    try:
        c2 = float(c2)
    except ValueError:
        print("Неправильно ввели!")
        c2 = input("Введите C2: ")

a1, b1, c1 = SortInc3(a1, b1, c1)
a2, b2, c2 = SortInc3(a2, b2, c2)

print("Первый набор:", a1, b1, c1)
print("Второй набор:", a2, b2, c2)
