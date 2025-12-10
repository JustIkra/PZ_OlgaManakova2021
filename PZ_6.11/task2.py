import random

n = int(input('Введите размер списка: '))
r = float(input('Введите число R: '))

a = []
i = 0
while i < n:
    a.append(random.randint(-50, 50))
    i += 1

print('Исходный список:', a)

min_diff = abs(a[0] - r)
closest = a[0]
i = 1
while i < n:
    if abs(a[i] - r) < min_diff:
        min_diff = abs(a[i] - r)
        closest = a[i]
    i += 1

print('Число R:', r)
print('Ближайший элемент:', closest)
