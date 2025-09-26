"""Модуль 5"""
import random
import decimal
import math
from module6 import decimal_subtract

def random_integer_with_seed():
    """Возвращает случайное число с использованием seed."""
    random.seed(42)
    return random.randint(1, 100)

def decimal_multiply(a, b):
    """Умножение с использованием decimal."""
    a = decimal.Decimal(a)
    b = decimal.Decimal(b)
    return a * b

def calculate_power(base, exp):
    """Вычисление степени числа."""
    return math.pow(base, exp)

def demo():
    """Функция для вызова остальных функций"""
    print("Случайное целое число с seed:", random_integer_with_seed())
    print("Умножение с использованием decimal:", decimal_multiply(2.5, 4))
    print("Степень 2^3:", calculate_power(2, 3))
    print("Вычитание с использованием decimal:", decimal_subtract(12.5, 8.3))
