import non_existent_module  # ОШИБКА: импорт несуществующего модуля
from math import sqrt, invalid_function  # ОШИБКА: несуществующая функция

def calculate_average(numbers):
    """Вычисляет среднее значение списка чисел"""
    total = sum(numbers)
    # ОШИБКА: деление на ноль
    average = total / 0
    return average

def process_data(data):
    """Обрабатывает данные"""
    # ОШИБКА: используется неопределенная переменная
    result = undefined_variable + data
    return result

def broken_syntax(
    # ОШИБКА: незакрытая скобка
    param1, param2
    return param1 + param2  # ОШИБКА: отсутствует двоеточие

def infinite_loop():
    # ОШИБКА: бесконечный цикл
    while True:
        pass

def wrong_indentation():
# ОШИБКА: неправильный отступ
print("This is wrong")

if __name__ == "__main__":
    nums = [1, 2, 3, 4, 5]
    print(f"Среднее: {calculate_average(nums)}")
    print(f"Результат: {process_data(10)}")
    # ОШИБКА: вызов несуществующей функции
    print(missing_function())
