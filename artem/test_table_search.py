from table_search import DEMO_ROWS, find_value, is_complete_row, show_result

tests = [
    ("Макет А", "Длина", "12"),
    ("  макет а  ", "  длина  ", "12"),
    ("Макет Б", "Длина", "18"),
    ("Макет А", "Ширина", None),
    ("Макет В", "Длина", None),
    ("   ", "Длина", None),
]

print("=== Проверка поиска по паре (оборудование, параметр) ===")
errors = 0

for equipment, parameter, expected in tests:
    result = find_value(equipment, parameter, DEMO_ROWS)

    if result is None:
        actual = None
    else:
        actual = result["значение"]

    if actual == expected:
        status = "ОК"
    else:
        status = "ОШИБКА"
        errors += 1

    print(f"[{status}] '{equipment}' / '{parameter}' | Ожидалось: {expected} | Получено: {actual}")

print("\n=== Проверка дубликата ===")
duplicate_rows = DEMO_ROWS + [
    {
        "оборудование": "  макет а  ",
        "параметр": "длина",
        "значение": "12",
        "единица": "см",
        "документ": "Учебная таблица макетов",
        "страница": 1,
        "таблица": "1",
        "примечание": "Условные данные",
    }
]
result = find_value("Макет А", "Длина", duplicate_rows)
if result is None:
    print("[ОК] Дубликат вернул None.")
else:
    print("[ОШИБКА] Дубликат не должен возвращать запись!")
    errors += 1
print("Вывод демонстрации:")
show_result("Макет А", "Длина", duplicate_rows)

print("\n=== Проверка записи без документа ===")
no_doc_row = dict(DEMO_ROWS[0])
no_doc_row["документ"] = ""
incomplete_rows = [no_doc_row, DEMO_ROWS[1]]
result = find_value("Макет А", "Длина", incomplete_rows)
if result is not None and not is_complete_row(result):
    print("[ОК] Запись найдена, но is_complete_row вернул False.")
else:
    print("[ОШИБКА] Запись без документа должна считаться неполной!")
    errors += 1
print("Вывод демонстрации:")
show_result("Макет А", "Длина", incomplete_rows)

print("\n=== Проверка пустой модели в демонстрации ===")
show_result("   ", "Длина", DEMO_ROWS)

print(f"\nИтог: ошибок = {errors}")
