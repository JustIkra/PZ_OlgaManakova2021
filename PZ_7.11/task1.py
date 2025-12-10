s = input('Введите строку: ')

print('Исходная строка:', s)

result = ''
i = 0
while i < len(s):
    result += s[i]
    if i < len(s) - 1:
        result += ' '
    i += 1

print('Результат:', result)
