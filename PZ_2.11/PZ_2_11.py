try:
    num = int(input("Введите двузначное число: "))
    tens = num // 10
    units = num % 10
    print("Десятки:", tens)
    print("Единицы:", units)
except ValueError:
    print("Ошибка: введите целое число")
