def shops_containing(shops, required_products):
    """Найти магазины с нужными товарами."""
    return {
        shop_name
        for shop_name, products in shops.items()
        if required_products <= products
    }


def shops_not_containing(shops, product):
    """Найти магазины без указанного товара."""
    return {
        shop_name
        for shop_name, products in shops.items()
        if product not in products
    }


def analyze_shops():
    """Выполнить анализ товаров в магазинах."""
    shops = {
        "Магнит": {
            "молоко",
            "соль",
            "сахар",
            "печенье",
            "сыр",
        },
        "Пятерочка": {"мясо", "молоко", "сыр"},
        "Перекресток": {
            "молоко",
            "творог",
            "сыр",
            "сахар",
            "печенье",
        },
        "Лента": {"печенье", "молоко", "сыр"},
    }
    return {
        "without_salt": shops_not_containing(shops, "соль"),
        "with_milk_cookie_cheese": shops_containing(
            shops, {"молоко", "печенье", "сыр"}
        ),
        "with_meat_and_milk": shops_containing(
            shops,
            {"мясо", "молоко"},
        ),
    }


def print_set(title, values):
    """Вывести множество."""
    print(title, ", ".join(sorted(values)) if values else "нет")


def main():
    """Вывести ответы на три пункта задания."""
    result = analyze_shops()
    print_set(
        "Магазины, где нельзя приобрести соль:",
        result["without_salt"],
    )
    print_set(
        "Где есть молоко, печенье и сыр:",
        result["with_milk_cookie_cheese"],
    )
    print_set(
        "Где есть мясо и молоко:",
        result["with_meat_and_milk"],
    )


if __name__ == "__main__":
    main()
