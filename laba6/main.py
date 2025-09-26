""" Лабораторная работа 6.
Здесь вызываются функции, импортированные из других модулей, для демонстрации их работы.
"""
from module1 import demo as demo_file1
from module2 import demo as demo_file2
from module3 import demo as demo_file3
from module4 import demo as demo_file4
from module5 import demo as demo_file5
from module6 import demo as demo_file6
from module7 import demo as demo_file7

def main():
    """ Функция для вызова"""
    print("Демонстрация работы всех функций:")

    print("\nФункции из  модуля 1:")
    demo_file1()

    print("\nФункции из модуля 2:")
    demo_file2()

    print("\nФункции из модуля 3:")
    demo_file3()

    print("\nФункции из модуля 4:")
    demo_file4()

    print("\nФункции из модуля 5:")
    demo_file5()

    print("\nФункции из модуля 6:")
    demo_file6()

    print("\nФункции из модуля 7:")
    demo_file7()

if __name__ == "__main__":
    main()
