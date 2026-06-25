import sqlite3
from pathlib import Path


DB_PATH = Path(__file__).with_name("business_trip_expenses.sqlite")


EXPENSES = [
    (
        1001,
        "Иванов",
        "Москва",
        45000,
        30000,
        "проезд",
        12600,
    ),
    (
        1002,
        "Петров",
        "Казань",
        38000,
        25000,
        "проживание",
        18400,
    ),
    (
        1003,
        "Сидоров",
        "Самара",
        41000,
        29000,
        "питание",
        7200,
    ),
    (
        1004,
        "Козлова",
        "Казань",
        52000,
        35000,
        "проезд",
        15900,
    ),
    (
        1005,
        "Морозов",
        "Сочи",
        60000,
        40000,
        "проживание",
        25000,
    ),
    (
        1006,
        "Васильев",
        "Москва",
        47000,
        31000,
        "питание",
        8100,
    ),
    (
        1007,
        "Николаев",
        "Ростов-на-Дону",
        35000,
        24000,
        "проезд",
        9800,
    ),
    (
        1008,
        "Смирнова",
        "Екатеринбург",
        56000,
        37000,
        "проживание",
        22100,
    ),
    (1009, "Федоров", "Самара", 39000, 27000, "связь", 2300),
    (
        1010,
        "Алексеева",
        "Сочи",
        62000,
        42000,
        "представительские",
        14500,
    ),
]


def create_schema(connection):
    """Создать таблицу статей расходов."""
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS expense_articles (
            order_number INTEGER PRIMARY KEY,
            surname TEXT NOT NULL,
            destination TEXT NOT NULL,
            payment REAL NOT NULL,
            advance REAL NOT NULL,
            expense_type TEXT NOT NULL,
            expense_sum REAL NOT NULL
        )
        """
    )
    connection.commit()


def seed_expenses(connection):
    """Заполнить таблицу."""
    connection.executemany(
        """
        INSERT OR REPLACE INTO expense_articles
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        EXPENSES,
    )
    connection.commit()


def rows_to_dicts(cursor):
    """Преобразовать строки SQLite в словари."""
    columns = [description[0] for description in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]


def search_by_destination(connection, destination):
    """Найти записи по месту командировки."""
    cursor = connection.execute(
        "SELECT * FROM expense_articles WHERE destination = ?",
        (destination,),
    )
    return rows_to_dicts(cursor)


def search_by_expense_type(connection, expense_type):
    """Найти записи по виду расходов."""
    cursor = connection.execute(
        "SELECT * FROM expense_articles WHERE expense_type = ?",
        (expense_type,),
    )
    return rows_to_dicts(cursor)


def search_by_order(connection, order_number):
    """Найти запись по номеру приказа."""
    cursor = connection.execute(
        "SELECT * FROM expense_articles WHERE order_number = ?",
        (order_number,),
    )
    return rows_to_dicts(cursor)


def update_advance_by_order(connection, order_number, advance):
    """Изменить аванс по номеру приказа."""
    connection.execute(
        "UPDATE expense_articles SET advance = ? WHERE order_number = ?",
        (advance, order_number),
    )
    connection.commit()


def update_destination_by_surname(connection, surname, destination):
    """Изменить место по фамилии."""
    connection.execute(
        "UPDATE expense_articles SET destination = ? WHERE surname = ?",
        (destination, surname),
    )
    connection.commit()


def update_expense_sum_by_type(connection, expense_type, expense_sum):
    """Изменить сумму расходов по виду."""
    connection.execute(
        "UPDATE expense_articles SET expense_sum = ? WHERE expense_type = ?",
        (expense_sum, expense_type),
    )
    connection.commit()


def delete_by_order(connection, order_number):
    """Удалить запись по номеру приказа."""
    connection.execute(
        "DELETE FROM expense_articles WHERE order_number = ?",
        (order_number,),
    )
    connection.commit()


def delete_by_destination(connection, destination):
    """Удалить записи по месту командировки."""
    connection.execute(
        "DELETE FROM expense_articles WHERE destination = ?",
        (destination,),
    )
    connection.commit()


def delete_by_expense_type(connection, expense_type):
    """Удалить записи по виду расходов."""
    connection.execute(
        "DELETE FROM expense_articles WHERE expense_type = ?",
        (expense_type,),
    )
    connection.commit()


def main():
    """Создать базу и выполнить запросы."""
    with sqlite3.connect(DB_PATH) as connection:
        create_schema(connection)
        seed_expenses(connection)
        print("Поиск по месту Казань:")
        print(search_by_destination(connection, "Казань"))
        print("Поиск по виду проживание:")
        print(search_by_expense_type(connection, "проживание"))
        print("Поиск по номеру приказа 1001:")
        print(search_by_order(connection, 1001))

        update_advance_by_order(connection, 1002, 26000)
        update_destination_by_surname(connection, "Федоров", "Уфа")
        update_expense_sum_by_type(connection, "связь", 2500)
        delete_by_order(connection, 1010)
        print("База обновлена")


if __name__ == "__main__":
    main()
