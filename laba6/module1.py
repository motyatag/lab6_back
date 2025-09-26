"""Модуль 1"""
import random
import math
from data_models import Person, Product, Order
from module2 import calculate_square_root

def random_integer():
    """Возвращает случайное целое число."""
    return random.randint(1, 100)

def calculate_area(radius):
    """Вычисление площади круга по радиусу."""
    return math.pi * math.pow(radius, 2)

def print_persons_list(persons: list[Person]):
    """Работа со списком объектов класса Person. (Пункт 9.2)"""
    for person in persons:
        print(f"Человек: {person.name}, возраст: {person.age}")

#Создание словаря с объектами Order
def create_order_dict():

    """Работа со словарём, где значения — объекты Order."""
    order1 = Order(1, Product("Ноутбук", 85000.0))
    order2 = Order(2, Product("Смартфон", 17000.0))
    orders = {order1.order_id: order1, order2.order_id: order2}
    for order_id, order in orders.items():
        print(f"Заказ {order_id}: {order.product.name}, цена: {order.product.price}")

# Модификация значений объекта data-класса
def modify_person(person):
    """Модификация атрибутов объекта Person."""
    person.age += 1  # увеличим возраст
    print(f"Возраст {person.name} теперь: {person.age}")

#Создание объекта data-класса на основе передаваемых параметров
def create_person(name: str, age: int) -> Person:
    """Создаёт объект Person из параметров. (Пункт 9.5)"""
    person = Person(name, age)
    print(f"Создан объект Person: {person}")
    return person


def demo():
    """Функция для вызова остальных функций"""
    person = create_person("Катя", 20)
    persons_list = [person, Person("Тема", 19)]
    print_persons_list(persons_list)
    create_order_dict()
    modify_person(person)
    print("Квадратный корень из 25:", calculate_square_root(25))
