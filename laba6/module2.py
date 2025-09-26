"""Модуль 2"""
import math
import random
import decimal
from data_models import Product
from module3 import calculate_factorial

def calculate_square_root(number):
    """Вычисление квадратного корня."""
    return math.sqrt(number)

def decimal_sum(a, b):
    """Вычисление суммы с использованием decimal."""
    a = decimal.Decimal(a)
    b = decimal.Decimal(b)
    return a + b

def random_float():
    """Возвращает случайное дробное число."""
    return random.uniform(1, 10)

def create_product(name, price):
    """Создание объекта Product и вывод информации."""
    product = Product(name, price)
    print(f"Создан продукт: {product.name}, цена: {product.price}")
    return product

def demo():
    """Функция для вызова остальных функций"""
    print("Квадратный корень из 16:", calculate_square_root(16))
    print("Сумма с использованием decimal:", decimal_sum(0.1, 0.2))
    print("Случайное дробное число:", random_float())
    print("Факториал числа 3:", calculate_factorial(3))
    product = create_product("Ноутбук", 80000.0)
    print(product)
