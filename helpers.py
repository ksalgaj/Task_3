import time

# Функция генерации уникального пользователя
def generate_unique_user():
    data = time.time_ns()
    return {
        "email": f"user_{data}@mail.ru",
        "password": f"password_{data}",
        "name": f"user_name_{data}"
    }