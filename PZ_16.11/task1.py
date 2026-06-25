class Product:
    """Класс товара."""

    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def info(self):
        """Вернуть информацию о товаре."""
        return (
            f"Название: {self.name}, "
            f"Цена: {self.price}, "
            f"Количество: {self.quantity}"
        )


class Figure:
    """Базовый класс фигуры."""

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        """Найти площадь."""
        return self.width * self.height

    def perimeter(self):
        """Найти периметр."""
        return 2 * (self.width + self.height)


class Rectangle(Figure):
    """Класс прямоугольника."""

    pass


class Square(Figure):
    """Класс квадрата."""

    def __init__(self, side):
        super().__init__(side, side)

    def area(self):
        """Найти площадь квадрата."""
        return self.width ** 2

    def perimeter(self):
        """Найти периметр квадрата."""
        return self.width * 4


def main():
    """Показать тестовые запуски классов."""
    product = Product("Ноутбук", 65000, 3)
    rectangle = Rectangle(4, 5)
    square = Square(4)

    print(product.info())
    print("Площадь прямоугольника:", rectangle.area())
    print("Периметр прямоугольн.:", rectangle.perimeter())
    print("Площадь квадрата:", square.area())
    print("Периметр квадрата:", square.perimeter())


if __name__ == "__main__":
    main()
