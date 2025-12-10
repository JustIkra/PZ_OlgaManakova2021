path = input('Введите полный путь к файлу: ')

print('Исходный путь:', path)

if path[0] == '\\':
    path = path[1:]

pos = path.find('\\')

if pos == -1:
    print('Результат:', '\\')
else:
    first_dir = path[:pos]
    print('Первый каталог:', first_dir)
