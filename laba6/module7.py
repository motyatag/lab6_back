"""Модуль 7"""
import random
import math
import decimal

def random_boolean():
    """Возвращает случайное булевое значение."""
    return random.choice([True, False])

def calculate_sin(angle):
    """Вычисление синуса угла в радианах."""
    return math.sin(angle)

def decimal_round(a, digits):
    """Округление числа с использованием decimal."""
    a = decimal.Decimal(a)
    return a.quantize(decimal.Decimal(10) ** -digits)

def demo():
    """Функция для вызова остальных функций"""
    print("Случайное булевое значение:", random_boolean())
    print("Синус угла 0:", calculate_sin(0))
    print("Округление с использованием decimal:", decimal_round(10.256, 2))
