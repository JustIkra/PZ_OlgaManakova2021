def rename_city_to_location(source):
    """Переименовать ключ city в location."""
    result = source.copy()
    if "city" in result:
        result["location"] = result.pop("city")
    return result


def remove_pear_if_exists(source):
    """Удалить грушу из словаря."""
    result = source.copy()
    if result.get("фрукт") == "груша":
        del result["фрукт"]
    return result


def main():
    """Выполнить задания варианта 11."""
    sample_dict = {
        "name": "Kelly",
        "age": 25,
        "salary": 8000,
        "city": "New york",
    }
    renamed_dict = rename_city_to_location(sample_dict)

    products = {
        "фрукт": "груша",
        "овощ": "морковь",
        "ягода": "смородина",
    }
    changed_products = remove_pear_if_exists(products)

    print("Исходный словарь:", sample_dict)
    print("Словарь с location:", renamed_dict)
    print("Первоначальный словарь:", products)
    print("Измененный словарь:", changed_products)


if __name__ == "__main__":
    main()
