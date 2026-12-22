# Условные данные (два вымышленных макета из IKA-28)
DEMO_ROWS = [
    {
        "оборудование": "Макет А",
        "параметр": "Длина",
        "значение": "12",
        "единица": "см",
        "документ": "Учебная таблица макетов",
        "страница": 1,
        "таблица": "1",
        "примечание": "Условные данные",
    },
    {
        "оборудование": "Макет Б",
        "параметр": "Длина",
        "значение": "18",
        "единица": "см",
        "документ": "Учебная таблица макетов",
        "страница": 1,
        "таблица": "1",
        "примечание": "Условные данные",
    },
]


def find_value(equipment, parameter, rows):
    """
    Ищет запись по паре (оборудование, параметр) после strip().casefold().
    Возвращает словарь записи при единственном совпадении, иначе None.
    """
    equipment_key = equipment.strip().casefold()
    parameter_key = parameter.strip().casefold()
    if equipment_key == "" or parameter_key == "":
        return None

    matches = []
    for row in rows:
        row_equipment = row.get("оборудование", "").strip().casefold()
        row_parameter = row.get("параметр", "").strip().casefold()
        if row_equipment == equipment_key and row_parameter == parameter_key:
            matches.append(row)

    if len(matches) == 1:
        return matches[0]
    return None


def is_complete_row(row):
    """
    Проверяет, что в записи заполнены 7 текстовых полей
    и поле 'страница' — целое число больше нуля.
    """
    text_fields = [
        "оборудование",
        "параметр",
        "значение",
        "единица",
        "документ",
        "таблица",
        "примечание",
    ]
    for field in text_fields:
        value = row.get(field, "")
        if type(value) is not str or value.strip() == "":
            return False

    page = row.get("страница")
    if type(page) is not int or page <= 0:
        return False

    return True


def show_result(equipment, parameter, rows):
    """
    Проверяет ввод до вызова find_value и полноту найденной записи.
    Если данных недостаточно или найден дубликат, число не выводится.
    """
    if equipment.strip() == "":
        print("Уточните модель оборудования.")
        return
    if parameter.strip() == "":
        print("Уточните название параметра.")
        return

    found = find_value(equipment, parameter, rows)
    if found is None:
        print("Однозначный ответ не найден. Уточните модель или параметр.")
        return

    if not is_complete_row(found):
        print("Запись неполная (отсутствует источник или обязательное поле). Значение не выведено.")
        return

    print("Оборудование:", found["оборудование"])
    print("Параметр:", found["параметр"])
    print("Значение:", found["значение"], found["единица"])
    print("Документ:", found["документ"])
    print("Страница:", found["страница"])
    print("Таблица/раздел:", found["таблица"])
    print("Примечание:", found["примечание"])


if __name__ == "__main__":
    equipment_input = input("Введите модель оборудования: ")
    parameter_input = input("Введите параметр: ")
    show_result(equipment_input, parameter_input, DEMO_ROWS)
