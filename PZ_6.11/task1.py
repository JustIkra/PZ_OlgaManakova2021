import random

n = int(input('Введите размер списка (четное число): '))
a = []
i = 0
while i < n:
    a.append(random.randint(1, 100))
    i += 1

print('Исходный список:', a)

print('Элементы с четными номерами:')
i = 1
while i < n:
    print(a[i], end=' ')
    i += 2
print()
