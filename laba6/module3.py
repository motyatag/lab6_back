"""Модуль 3"""
import math
import random
import locale
from data_models import Order, Product, Person
from module4 import calculate_log

def calculate_factorial(number):
    """Вычисление факториала числа."""
    return math.factorial(number)

def set_locale(lang):
    """Устанавливает локаль."""
    locale.setlocale(locale.LC_ALL, lang)

def random_sample():
    """Возвращает случайную выборку из списка."""
    items = ['карамель', 'ваниль', 'шоколад', 'малина']
    return random.sample(items, 2)

def create_order(order_id, product):
    """Создание объекта Order и вывод информации."""
    order = Order(order_id, product)
    print(f"Создан заказ: {order.order_id}, продукт: {order.product.name}")
    return order

# Передача объекта data-класса как параметра
def print_person_info(person: Person):
    """Выводит информацию о человеке."""
    print(f"Имя: {person.name}, возраст: {person.age}")

def demo():
    """Функция для вызова остальных функций"""
    print("Факториал числа 3:", calculate_factorial(3))
    set_locale('ru_RU.UTF-8')
    print("Локаль установлена:", locale.getlocale())
    print("Случайная выборка:", random_sample())
    print("Логарифм числа 121:", calculate_log(121))
    order = create_order(101, Product("Фен", 15000.0))
    print(order)
    person1 = ("Марина", 20)
    person2 = ("Мотя", 20)
    print(person1)
    print(person2)
