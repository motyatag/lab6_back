"""Модуль 6"""
import locale
import math
import decimal
from module7 import random_boolean

def get_currency_symbol():
    """Возвращает символ валюты в текущей локали."""
    return locale.localeconv()['currency_symbol']

def calculate_cosine(angle):
    """Вычисление косинуса угла в радианах."""
    return math.cos(angle)

def decimal_subtract(a, b):
    """Вычитание с использованием decimal."""
    a = decimal.Decimal(a)
    b = decimal.Decimal(b)
    return a - b

def demo():
    """Функция для вызова остальных функций"""
    print("Символ валюты:", get_currency_symbol())
    print("Косинус угла 0:", calculate_cosine(0))
    print("Вычитание с использованием decimal:", decimal_subtract(10.5, 2.3))
    print("Случайное булевое значение:", random_boolean())
