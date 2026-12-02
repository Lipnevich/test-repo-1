def calculate_average(numbers):
    """Вычисляет среднее значение списка чисел"""
    total = sum(numbers)
    # ОШИБКА: деление на ноль, если список пустой
    average = total / 0
    return average

def process_data(data):
    """Обрабатывает данные"""
    # ОШИБКА: используется неопределенная переменная
    result = undefined_variable + data
    return result

if __name__ == "__main__":
    nums = [1, 2, 3, 4, 5]
    print(f"Среднее: {calculate_average(nums)}")
    print(f"Результат: {process_data(10)}")
