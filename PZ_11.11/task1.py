from string import punctuation


TASK_STRING = (
    r'--msg-template="$FileDir$\{path}:'
    r'{line}:{column}:{C}:({symbol}){msg}"'
)


def min_positive(numbers):
    """Найти минимум среди положительных."""
    positives = [item for item in numbers if item > 0]
    return min(positives) if positives else None


def multiples_of_five(numbers):
    """Выбрать элементы, кратные пяти."""
    return [item for item in numbers if item % 5 == 0]


def average(numbers):
    """Найти среднее арифметическое."""
    return sum(numbers) / len(numbers) if numbers else 0


def punctuation_only(source):
    """Оставить только пунктуацию."""
    return "".join(char for char in source if char in punctuation)


def main():
    """Вывести результаты двух заданий."""
    numbers = [-10, 15, 3, 25, -5, 7, 40, 12]
    divisible_by_five = multiples_of_five(numbers)

    print("Исходная последовательность:", numbers)
    print("Мин. положительное:", min_positive(numbers))
    print("Элементы, кратные пяти:", divisible_by_five)
    print("Среднее *5:", average(divisible_by_five))
    print("Исходная строка:", TASK_STRING)
    print(
        "Символы пунктуации:",
        punctuation_only(TASK_STRING),
    )


if __name__ == "__main__":
    main()
