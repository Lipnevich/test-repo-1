def process_list(items):
    """Обрабатывает список элементов"""
    # ОШИБКА: не проверяется, что items не None
    result = []
    for item in items:
        # ОШИБКА: предполагается, что item имеет метод strip()
        result.append(item.strip())
    return result

def calculate_total(prices):
    """Вычисляет общую сумму"""
    total = 0
    for price in prices:
        # ОШИБКА: не проверяется тип данных
        total += price
    # ОШИБКА: возвращается строка вместо числа
    return str(total)

def get_user_age(user):
    """Получает возраст пользователя"""
    # ОШИБКА: нет проверки на существование ключа
    return user['age']
