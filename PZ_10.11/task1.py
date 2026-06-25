from pathlib import Path
from string import punctuation


DATA_FILE = Path(__file__).with_name("numbers.txt")
RESULT_FILE = Path(__file__).with_name("numbers_result.txt")
SOURCE_TEXT = (
    Path(__file__).parents[2]
    / "к ПЗ № 10"
    / "text18-11.txt"
)
SHORTEST_TEXT = Path(__file__).with_name("shortest_line.txt")


def read_text_with_fallback(path):
    """Прочитать файл в UTF-8 или UTF-16."""
    for encoding in ("utf-8", "utf-16"):
        try:
            return path.read_text(encoding=encoding)
        except UnicodeError:
            pass
    return path.read_text(encoding="utf-8", errors="replace")


def analyze_numbers(numbers):
    """Обработать числа."""
    half = len(numbers) // 2
    positive_count = sum(
        1
        for item in numbers[:half]
        if item > 0
    )
    return {
        "source": numbers,
        "count": len(numbers),
        "minimum": min(numbers),
        "positive_first_half_count": positive_count,
    }


def write_number_files(
    numbers,
    source_path=DATA_FILE,
    result_path=RESULT_FILE,
):
    """Создать файлы."""
    source_path.write_text(" ".join(map(str, numbers)), encoding="utf-8")
    result = analyze_numbers(numbers)
    lines = [
        "Исходные данные: "
        + " ".join(map(str, result["source"])),
        f"Количество элементов: {result['count']}",
        f"Минимальный элемент: {result['minimum']}",
        (
            "Положит. в 1 половине: "
            f"{result['positive_first_half_count']}"
        ),
    ]
    result_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return result


def process_text_file(source_path=SOURCE_TEXT, result_path=SHORTEST_TEXT):
    """Обработать текстовый файл."""
    text = read_text_with_fallback(source_path)
    lines = text.splitlines()
    shortest_line = min(lines, key=len) if lines else ""
    punctuation_count = sum(
        1
        for char in text
        if char in punctuation or char in "—«»…"
    )
    result_path.write_text(shortest_line + "\n", encoding="utf-8")
    return {
        "text": text,
        "punctuation_count": punctuation_count,
        "shortest_line": shortest_line,
    }


def main():
    """Выполнить две задачи."""
    numbers = [-8, 4, 0, 12, -3, 7, 15, -2, 9, 6]
    number_result = write_number_files(numbers)
    text_result = process_text_file()

    print("Исходные данные:", number_result["source"])
    print("Количество элементов:", number_result["count"])
    print("Минимальный элемент:", number_result["minimum"])
    print(
        "Положит. в 1 половине:",
        number_result["positive_first_half_count"],
    )
    print("\nСодержимое файла:")
    print(text_result["text"])
    print("Пунктуация:", text_result["punctuation_count"])
    print("Короткая строка:", text_result["shortest_line"])


if __name__ == "__main__":
    main()
