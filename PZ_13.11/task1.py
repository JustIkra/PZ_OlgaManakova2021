import re
from pathlib import Path


SOURCE_FILE = (
    Path(__file__).parents[2]
    / "Для ПЗ Регулярные выражения"
    / "Dostoevsky.txt"
)
RESULT_FILE = Path(__file__).with_name("dostoevsky_1857.txt")


def extract_1857_block(text):
    """Выбрать блок текста за 1857 год."""
    block = []
    is_needed_year = False

    for line in text.splitlines():
        if re.search(r"1857\s+год", line):
            is_needed_year = True
        elif is_needed_year and re.match(r"\d{4}", line.strip()):
            break

        if is_needed_year:
            block.append(line)

    return "\n".join(block).strip()


def save_1857_block(source_path=SOURCE_FILE, result_path=RESULT_FILE):
    """Сохранить блок в файл."""
    text = source_path.read_text(encoding="utf-8")
    block = extract_1857_block(text)
    result_path.write_text(block + ("\n" if block else ""), encoding="utf-8")
    return block


def main():
    """Вывести блок информации за 1857 год."""
    block = save_1857_block()
    print("Блок информации за 1857 год:")
    print(block if block else "Информация не найдена")


if __name__ == "__main__":
    main()
