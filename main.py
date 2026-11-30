from history_storage import HistoryStorage
from services.plate_finder import find_plates
from services.plate_validator import validate_plate
from sources.file_source import FileSource
from sources.web_source import WebSource

from exceptions.file_source_error import FileSourceError
from exceptions.web_source_error import WebSourceError
from exceptions.history_error import HistoryError


history = HistoryStorage()


def show_results(results):
    """Выводит результаты проверки."""

    if not results:
        print("Номера не найдены.")
        return

    for result in results:
        plate_type = (
            result.plate_type.value
            if result.plate_type
            else "Неизвестно"
        )

        print(
            f"  {result} | "
            f"{plate_type} | "
            f"{result.reason}"
        )

        try:
            history.save_result(result)
        except HistoryError as error:
            print(error)


def check_one_plate():
    """Проверяет один номер."""

    number = input("Введите регистрационный знак: ").strip()

    if not number:
        print("Пустой ввод.")
        return

    result = validate_plate(number)
    show_results([result])


def search_in_text():
    """Ищет номера в пользовательском тексте."""

    text = input("Введите текст: ")

    if not text.strip():
        print("Пустой ввод.")
        return

    results = find_plates(text)
    show_results(results)


def search_in_file():
    """Ищет номера в локальном файле."""

    path = input("Введите путь к файлу: ").strip()

    try:
        source = FileSource(path)
        text = source.read()

        results = find_plates(text)
        show_results(results)

    except FileSourceError as error:
        print(error)


def search_on_web():
    """Ищет номера на веб-странице."""

    url = input("Введите URL страницы: ").strip()

    try:
        source = WebSource(url)
        text = source.read()

        results = find_plates(text)
        show_results(results)

    except WebSourceError as error:
        print(error)


def show_history():
    """Показывает историю проверок."""

    try:
        records = history.get_history()

        if not records:
            print("История пуста.")
            return

        print("\nИстория проверок:")

        for record in records:
            print(record)

    except HistoryError as error:
        print(error)


def main():
    """Запускает главное меню."""

    actions = {
        "1": check_one_plate,
        "2": search_in_text,
        "3": search_in_file,
        "4": search_on_web,
        "5": show_history,
    }

    try:
        while True:
            print("\n===== Проверка регистрационных знаков =====")
            print("1. Проверить один номер")
            print("2. Найти номера в тексте")
            print("3. Найти номера в файле")
            print("4. Найти номера на веб-странице")
            print("5. Показать историю")
            print("0. Выход")

            choice = input("Выберите действие: ").strip()

            if choice == "0":
                break

            if choice in actions:
                actions[choice]()
            else:
                print("Некорректный пункт меню.")
    except (EOFError, KeyboardInterrupt):
        print()

    print("Программа завершена.")


if __name__ == "__main__":
    main()
