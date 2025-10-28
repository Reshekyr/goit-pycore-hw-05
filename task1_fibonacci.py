"""
Завдання 1. Caching Fibonacci з використанням замикання та рекурсії.
"""
from __future__ import annotations

from typing import Callable, Dict


def caching_fibonacci() -> Callable[[int], int]:
    """
    Повертає внутрішню функцію fibonacci(n), яка обчислює n-те число Фібоначчі
    з кешуванням результатів у замиканні.

    >>> fib = caching_fibonacci()
    >>> fib(10)
    55
    >>> fib(15)
    610
    """
    cache: Dict[int, int] = {0: 0, 1: 1}

    def fibonacci(n: int) -> int:
        if n < 0:
            raise ValueError("n має бути невід'ємним цілим числом")
        if n in cache:
            return cache[n]
        # Рекурсивне обчислення з кешуванням
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    return fibonacci


if __name__ == "__main__":
    fib = caching_fibonacci()
    print(fib(10))  # 55
    print(fib(15))  # 610
