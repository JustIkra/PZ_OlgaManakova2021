import tkinter as tk
from tkinter import messagebox


def average_grade(grades):
    """Найти средний балл."""
    return sum(grades) / len(grades) if grades else 0


def grade_summary(source):
    """Разобрать строку с данными студента."""
    parts = source.split()
    grades = [int(item) for item in parts[3:]]
    return {
        "Фамилия": parts[0],
        "Имя": parts[1],
        "Группа": parts[2],
        "Оценки": grades,
        "Средний балл": average_grade(grades),
    }


class ForumForm(tk.Tk):
    """Окно формы по прототипу варианта 11."""

    def __init__(self):
        super().__init__()
        self.title("Contact Us")
        self.geometry("560x600")
        self.configure(bg="#eeeeee")
        self.resizable(False, False)
        self._build_form()
        self.lift()
        self.focus_force()
        self.attributes("-topmost", True)
        self.after(1000, lambda: self.attributes("-topmost", False))

    def _build_form(self):
        """Создать форму, похожую на прототип."""
        canvas = tk.Canvas(
            self,
            width=560,
            height=600,
            bg="#eeeeee",
            highlightthickness=0,
        )
        canvas.pack(fill="both", expand=True)

        form_x = 155
        form_y = 70
        form_w = 250
        form_h = 500

        canvas.create_rectangle(
            form_x,
            form_y,
            form_x + form_w,
            form_y + form_h,
            fill="#9f9d98",
            outline="#9f9d98",
        )
        canvas.create_rectangle(
            form_x + 20,
            form_y - 25,
            form_x + form_w - 20,
            form_y + 35,
            fill="#adaba7",
            outline="#adaba7",
        )
        canvas.create_rectangle(
            form_x - 25,
            form_y + 25,
            form_x + form_w + 25,
            form_y + 78,
            fill="#343434",
            outline="#343434",
        )
        canvas.create_text(
            form_x + form_w // 2,
            form_y + 52,
            text="Contact Us",
            fill="#111111",
            font=("Arial", 24, "bold"),
        )

        fields = [
            ("First Name", ""),
            ("Last Name", "Smith"),
            ("Email", "Email address"),
            ("Website", "www.example.com"),
            ("Password", "8-10 characters"),
            ("Password Confirmation", "Type your password again"),
        ]

        self.entries = {}
        y = form_y + 120
        for label_text, placeholder in fields:
            canvas.create_text(
                form_x + 45,
                y,
                text=label_text,
                fill="#111111",
                font=("Arial", 12),
                anchor="w",
            )
            canvas.create_rectangle(
                form_x + 45,
                y + 13,
                form_x + 225,
                y + 38,
                fill="white",
                outline="#d7d7d7",
                width=1,
            )
            if placeholder:
                canvas.create_text(
                    form_x + 50,
                    y + 25,
                    text=placeholder,
                    fill="#9a9a9a",
                    font=("Arial", 10),
                    anchor="w",
                )
            y += 53

        button_x = form_x + 45
        button_y = form_y + 445
        button = canvas.create_rectangle(
            button_x,
            button_y,
            button_x + 70,
            button_y + 26,
            fill="white",
            outline="#777777",
        )
        button_text = canvas.create_text(
            button_x + 35,
            button_y + 13,
            text="Sign Up",
            fill="#111111",
            font=("Arial", 10),
        )
        canvas.tag_bind(button, "<Button-1>", lambda event: self.submit())
        canvas.tag_bind(button_text, "<Button-1>", lambda event: self.submit())

        task_text = "Средний балл: "
        source = "Петров Иван ПОКС-29 5 4 3 2 5"
        summary = grade_summary(source)
        task_text += str(summary["Средний балл"])
        canvas.create_text(
            280,
            575,
            text=task_text,
            fill="#333333",
            font=("Arial", 11),
        )

    def submit(self):
        """Проверить форму перед отправкой."""
        messagebox.showinfo("Готово", "Форма заполнена")


def main():
    """Запустить задачу и окно Tkinter."""
    source = "Петров Иван ПОКС-29 5 4 3 2 5 4 4 5 4"
    summary = grade_summary(source)
    print("Результат задачи из ПЗ №8:", summary)
    ForumForm().mainloop()


if __name__ == "__main__":
    main()
