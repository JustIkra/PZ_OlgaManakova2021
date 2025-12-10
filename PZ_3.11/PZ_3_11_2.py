n = input("Введите число от 1 до 999: ")
while type(n) != int:
    try:
        n = int(n)
    except ValueError:
        print("Неправильно ввели!")
        n = input("Введите число от 1 до 999: ")

if n % 2 == 0:
    parity = "четное"
else:
    parity = "нечетное"

if 1 <= n <= 9:
    digits = "однозначное"
elif 10 <= n <= 99:
    digits = "двузначное"
elif 100 <= n <= 999:
    digits = "трехзначное"
else:
    digits = "число вне диапазона"

print(f"{parity} {digits} число")
