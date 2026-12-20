import os
from pathlib import Path
import subprocess
import tkinter as tk
from tkinter import ttk


EXECUTABLE = Path(__file__).resolve().parent / "build" / (
    "calculator.exe" if os.name == "nt" else "calculator"
)


def calculate(left: str, operation: str, right: str) -> str:
    try:
        run = subprocess.run(
            [str(EXECUTABLE), left.strip().replace(",", "."), operation,
             right.strip().replace(",", ".")],
            capture_output=True,
            text=True,
            timeout=5,
            creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0,
        )
    except FileNotFoundError:
        return "Сначала соберите модуль C++ по инструкции в README."
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return "Не удалось запустить модуль C++ или получить ответ."

    if run.returncode == 0:
        return f"Результат: {run.stdout.strip()}"
    return {
        2: "Введите два числа и выберите операцию.",
        3: "Деление на ноль невозможно.",
        4: "Результат выходит за допустимый диапазон.",
    }.get(run.returncode, "Модуль C++ завершился с ошибкой.")


def create_window() -> tk.Tk:
    window = tk.Tk()
    window.title("Калькулятор C++ и Python")
    window.resizable(False, False)
    frame = ttk.Frame(window, padding=20)
    frame.grid()
    left = tk.StringVar()
    right = tk.StringVar()
    operation = tk.StringVar(value="+")
    result = tk.StringVar(value="Введите два числа.")

    ttk.Label(frame, text="Первое число").grid(row=0, column=0, sticky="w")
    ttk.Label(frame, text="Операция").grid(row=0, column=1, padx=10)
    ttk.Label(frame, text="Второе число").grid(row=0, column=2, sticky="w")
    first_input = ttk.Entry(frame, textvariable=left, width=17)
    first_input.grid(row=1, column=0)
    ttk.Combobox(frame, textvariable=operation, values=("+", "-", "*", "/"),
                 state="readonly", width=8).grid(row=1, column=1, padx=10)
    ttk.Entry(frame, textvariable=right, width=17).grid(row=1, column=2)

    def submit() -> None:
        result.set(calculate(left.get(), operation.get(), right.get()))

    ttk.Button(frame, text="Вычислить", command=submit).grid(
        row=2, column=0, columnspan=3, pady=14
    )
    ttk.Label(frame, textvariable=result, wraplength=310).grid(
        row=3, column=0, columnspan=3, sticky="w"
    )
    window.bind("<Return>", lambda event: submit())
    first_input.focus_set()
    return window


if __name__ == "__main__":
    create_window().mainloop()
