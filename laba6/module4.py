"""Модуль 4"""
import math
import decimal
import locale
from module5 import calculate_power

def calculate_log(number):
    """Вычисление натурального логарифма."""
    return math.log(number)

def decimal_divide(a, b):
    """Деление с использованием decimal."""
    a = decimal.Decimal(a)
    b = decimal.Decimal(b)
    return a / b

def format_currency(amount):
    """Форматирование валюты с использованием локали."""
    return locale.currency(amount, grouping=True)

def demo():
    """Функция для вызова остальных функций"""
    print("Натуральный логарифм от 100:", calculate_log(100))
    print("Деление с использованием decimal:", decimal_divide(10.5, 2.3))
    print("Форматированная валюта:", format_currency(123456.789))
    print("Число 5 в степени 2:", calculate_power(5, 2))
