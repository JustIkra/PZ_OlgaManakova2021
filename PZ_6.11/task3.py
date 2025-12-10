import random

n = int(input('Введите размер списка: '))
a = []
i = 0
while i < n:
    a.append(random.randint(1, 100))
    i += 1

print('Исходный список:', a)

i = 0
while i < n - 1:
    a[i] = a[i + 1]
    i += 1
a[n - 1] = 0

print('Результат после сдвига влево:', a)
