def row_sum_product(matrix, row_number):
    """Найти сумму и произведение строки."""
    row = matrix[row_number - 1]
    product = 1
    for item in row:
        product *= item
    return sum(row), product


def second_half_sum(matrix):
    """Найти сумму второй половины матрицы."""
    elements = [item for row in matrix for item in row]
    return sum(elements[len(elements) // 2:])


def print_matrix(matrix):
    """Вывести матрицу по строкам."""
    for row in matrix:
        print(row)


def read_row_number(max_row):
    """Считать корректный номер строки."""
    while True:
        try:
            prompt = f"Номер строки от 1 до {max_row}: "
            row_number = int(input(prompt))
            if 1 <= row_number <= max_row:
                return row_number
            print("Номер строки вне диапазона")
        except ValueError:
            print("Введите целое число")


def main():
    """Выполнить задания с матрицей."""
    matrix = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
        [13, 14, 15, 16],
    ]
    print("Исходная матрица:")
    print_matrix(matrix)

    row_number = read_row_number(len(matrix))
    row_sum, row_product = row_sum_product(matrix, row_number)
    print(f"Сумма строки {row_number}: {row_sum}")
    print(
        f"Произведение строки {row_number}:",
        row_product,
    )
    print(
        "Сумма второй половины матрицы:",
        second_half_sum(matrix),
    )


if __name__ == "__main__":
    main()
