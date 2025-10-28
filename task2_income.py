"""
Завдання 2. Генератор чисел з тексту та підсумовування прибутку.
"""
from __future__ import annotations

import re
from typing import Callable, Generator


_NUMBER_RE = re.compile(r"(?<=\s)[+-]?\d+(?:\.\d+)?(?=\s)")


def generator_numbers(text: str) -> Generator[float, None, None]:
    """
    Ітерує по всіх дійсних числах у тексті. Умови: числа
    коректні та відокремлені пробілами з обох боків.
    Щоб коректно обробити краї рядка, текст доповнюємо пробілами.
    """
    padded = f" {text} "
    for m in _NUMBER_RE.finditer(padded):
        yield float(m.group(0))


def sum_profit(text: str, func: Callable[[str], Generator[float, None, None]]) -> float:
    """
    Повертає суму всіх чисел, знайдених генератором func(text).
    """
    return round(sum(func(text)), 2)


if __name__ == "__main__":
    text = (
        "Загальний дохід працівника складається з декількох частин: "
        " 1000.01 як основний дохід, доповнений додатковими надходженнями "
        " 27.45 і 324.00 доларів."
    )
    total_income = sum_profit(text, generator_numbers)
    print(f"Загальний дохід: {total_income}")  # 1351.46
