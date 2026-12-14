import tkinter as tk
from tkinter import messagebox
import json
from pathlib import Path


def load_theme():
    json_path = Path(__file__).resolve().parent.parent / "artem" / "Учебная_тема.json"
    with open(json_path, "r", encoding="utf-8") as f:
        return json.load(f)


def make_hover(button, normal_bg, hover_bg, normal_fg="black", hover_fg="black"):
    button.config(bg=normal_bg, fg=normal_fg, activebackground=hover_bg, activeforeground=hover_fg)
    button.bind("<Enter>", lambda e: button.config(bg=hover_bg, fg=hover_fg))
    button.bind("<Leave>", lambda e: button.config(bg=normal_bg, fg=normal_fg))


root = tk.Tk()
root.title("Помощник оператора — учебный пример")
root.geometry("750x650")

main_frame = tk.Frame(root)
main_frame.pack(fill="both", expand=True)


def show_reference():
    for widget in main_frame.winfo_children():
        widget.destroy()

    tk.Label(main_frame, text="Справочник (учебный пример)",
             font=("Arial", 13, "bold")).pack(anchor="w", padx=10, pady=(10, 0))

    tk.Label(main_frame, text="Запрос:").pack(anchor="w", padx=10, pady=(10, 0))

    entry = tk.Entry(main_frame, width=50)
    entry.pack(padx=10, pady=5)

    input_label = tk.Label(main_frame, text="Здесь появится то, что вы ввели",
                           wraplength=700, justify="left")
    input_label.pack(anchor="w", padx=10)

    card = tk.Frame(main_frame, borderwidth=1, relief="solid", padx=10, pady=8)
    card.pack(fill="x", padx=10, pady=5)

    card_name = tk.Label(card, text="", anchor="w", justify="left", wraplength=680)
    card_name.pack(anchor="w")
    card_answer = tk.Label(card, text="", anchor="w", justify="left", wraplength=680)
    card_answer.pack(anchor="w")
    card_doc = tk.Label(card, text="", anchor="w", justify="left", wraplength=680)
    card_doc.pack(anchor="w")
    card_page = tk.Label(card, text="", anchor="w", justify="left")
    card_page.pack(anchor="w")

    def check_input():
        text = entry.get().strip()
        card_name.config(text="")
        card_answer.config(text="")
        card_doc.config(text="")
        card_page.config(text="")

        if not text:
            input_label.config(text="Введите запрос")
            return

        input_label.config(text=f"Вы ввели: {text}")
        card_name.config(text="Название: DIAGNOSIS")
        card_answer.config(text="Ответ: отображение аварийных сообщений")
        card_doc.config(text="Документ: Prilizhenie po KEDM.pdf")
        card_page.config(text="Страница: 6")

    btn_input = tk.Button(main_frame, text="Ввод", command=check_input)
    btn_input.pack(pady=10)
    make_hover(btn_input, "#e1e1e1", "#c0c0c0")

    btn_back_ref = tk.Button(main_frame, text="← Назад в меню", command=show_menu)
    btn_back_ref.pack(pady=10)
    make_hover(btn_back_ref, "#e1e1e1", "#c0c0c0")


def show_training():
    for widget in main_frame.winfo_children():
        widget.destroy()

    theme = load_theme()

    tk.Label(main_frame, text="Обучение", font=("Arial", 13, "bold"),
             anchor="w", justify="left").pack(anchor="w", padx=10, pady=(10, 5))

    tk.Label(main_frame, text=f"Тема: {theme['тема']}",
             font=("Arial", 11, "bold"), wraplength=720, justify="left",
             anchor="w").pack(anchor="w", padx=10, pady=(5, 0))

    tk.Label(main_frame, text=f"Оборудование: {theme['оборудование']}",
             wraplength=720, justify="left",
             anchor="w").pack(anchor="w", padx=10)

    tk.Label(main_frame, text=f"Статус: {theme['статус']}",
             fg="darkred", wraplength=720, justify="left",
             anchor="w").pack(anchor="w", padx=10)

    tk.Label(main_frame,
             text="Учебный пример. Не является допуском к работе.",
             fg="red", font=("Arial", 10, "bold"),
             wraplength=720, justify="left",
             anchor="w").pack(anchor="w", padx=10, pady=(5, 10))

    btn_back_train = tk.Button(main_frame, text="← Назад в меню", command=show_menu)
    btn_back_train.pack(side="bottom", anchor="w", padx=10, pady=10)
    make_hover(btn_back_train, "#e1e1e1", "#c0c0c0")

    canvas = tk.Canvas(main_frame, borderwidth=0)
    scrollbar = tk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
    scroll_frame = tk.Frame(canvas)

    scroll_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True, padx=(10, 0), pady=5)
    scrollbar.pack(side="right", fill="y", pady=5)

    tk.Label(scroll_frame, text="Материал:", font=("Arial", 11, "bold"),
             anchor="w", justify="left").pack(anchor="w", pady=(0, 5))
    tk.Label(scroll_frame, text=theme["материал"], wraplength=680,
             justify="left", anchor="w").pack(anchor="w", pady=(0, 15))

    question_vars = []

    for q in theme["вопросы"]:
        q_frame = tk.LabelFrame(scroll_frame, text=f"Вопрос {q['номер']}",
                                padx=10, pady=8)
        q_frame.pack(fill="x", pady=5, anchor="w")

        tk.Label(q_frame, text=q["вопрос"], wraplength=650,
                 justify="left", font=("Arial", 10, "bold"),
                 anchor="w").pack(anchor="w", pady=(0, 5))

        var = tk.IntVar(value=0)
        question_vars.append(var)

        for idx, option in enumerate(q["варианты"], start=1):
            tk.Radiobutton(q_frame, text=option, variable=var, value=idx,
                           wraplength=620, justify="left",
                           anchor="w").pack(anchor="w")

    def check_answers():
        messagebox.showinfo(
            "Проверка",
            "Подсчёт правильных ответов будет реализован в задании IKA-24."
        )

    btn_check = tk.Button(scroll_frame, text="Проверить", command=check_answers)
    btn_check.pack(pady=10)
    make_hover(btn_check, "#e1e1e1", "#c0c0c0")


def show_menu():
    for widget in main_frame.winfo_children():
        widget.destroy()

    tk.Label(main_frame, text="Помощник оператора",
             font=("Arial", 15, "bold")).pack(pady=(30, 20))

    btn_train = tk.Button(main_frame, text="Обучение", width=25, height=2,
                          command=show_training)
    btn_train.pack(pady=10)
    make_hover(btn_train, "#e1e1e1", "#c0c0c0")

    btn_ref = tk.Button(main_frame, text="Справочник", width=25, height=2,
                        command=show_reference)
    btn_ref.pack(pady=10)
    make_hover(btn_ref, "#e1e1e1", "#c0c0c0")


show_menu()
root.mainloop()