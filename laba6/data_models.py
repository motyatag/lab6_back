""" Вспомогательный файл для дата-классов
"""
from dataclasses import dataclass

@dataclass
class Person:
    """Класс, представляющий человека."""
    name: str
    age: int

@dataclass
class Product:
    """Класс, представляющий товар."""
    name: str
    price: float

@dataclass
class Order:
    """Класс, представляющий заказ."""
    order_id: int
    product: Product
