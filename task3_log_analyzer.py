"""
Завдання 3 (не обов'язкове). Аналізатор логів.
"""
from __future__ import annotations

import argparse
from typing import Dict, List, TypedDict


class LogItem(TypedDict):
    date: str
    time: str
    level: str
    message: str


def parse_log_line(line: str) -> LogItem:
    """
    Парсить рядок логу формату:
    YYYY-MM-DD HH:MM:SS LEVEL Message...
    """
    parts = line.rstrip("\n").split(" ", 3)
    if len(parts) < 4:
        raise ValueError(f"Неправильний формат логу: {line!r}")

    date, time, level, message = parts[0], parts[1], parts[2], parts[3]
    return {"date": date, "time": time, "level": level, "message": message}


def load_logs(file_path: str) -> List[LogItem]:
    """
    Зчитує файл і повертає список записів-словників.
    Обробляє помилки відсутності файлу та читання.
    """
    logs: List[LogItem] = []
    try:
        with open(file_path, "r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                try:
                    logs.append(parse_log_line(line))
                except ValueError:
                    # Пропускаємо биті рядки, але можна і логувати
                    continue
    except FileNotFoundError as e:
        raise FileNotFoundError(f"Файл не знайдено: {file_path}") from e
    except OSError as e:
        raise OSError(f"Помилка читання файлу: {e}") from e
    return logs


def filter_logs_by_level(logs: List[LogItem], level: str) -> List[LogItem]:
    """
    Повертає тільки записи заданого рівня.
    """
    level_upper = level.upper()
    return list(filter(lambda item: item["level"] == level_upper, logs))


def count_logs_by_level(logs: List[LogItem]) -> Dict[str, int]:
    """
    Повертає кількість записів за рівнями.
    """
    counts: Dict[str, int] = {}
    for lvl in map(lambda x: x["level"], logs):
        counts[lvl] = counts.get(lvl, 0) + 1
    return counts


def display_log_counts(counts: Dict[str, int]) -> None:
    """
    Виводить таблицю кількостей у консоль.
    """
    levels = ["INFO", "DEBUG", "ERROR", "WARNING"]
    print("Рівень логування | Кількість")
    print("-----------------|----------")
    for lvl in levels:
        print(f"{lvl:<16} | {counts.get(lvl, 0)}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Аналізатор логів: підрахунок і фільтрація за рівнем."
    )
    parser.add_argument("file", help="Шлях до файлу логів")
    parser.add_argument(
        "level",
        nargs="?",
        help="(Необов'язково) рівень логування для детального виводу (info/debug/error/warning)",
    )
    args = parser.parse_args()

    logs = load_logs(args.file)
    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    if args.level:
        level = args.level.upper()
        filtered = filter_logs_by_level(logs, level)
        if filtered:
            print(f"\nДеталі логів для рівня '{level}':")
            for item in filtered:
                print(f"{item['date']} {item['time']} - {item['message']}")
        else:
            print(f"\nНемає записів рівня '{level}'.")


if __name__ == "__main__":
    main()
