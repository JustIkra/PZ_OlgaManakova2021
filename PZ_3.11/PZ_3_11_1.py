a = input("Введите первое число: ")
while type(a) != int:
    try:
        a = int(a)
    except ValueError:
        print("Неправильно ввели!")
        a = input("Введите первое число: ")

b = input("Введите второе число: ")
while type(b) != int:
    try:
        b = int(b)
    except ValueError:
        print("Неправильно ввели!")
        b = input("Введите второе число: ")

if a % 2 == b % 2:
    print("Да, числа A и B имеют одинаковую четность")
else:
    print("Нет, числа A и B имеют разную четность")
