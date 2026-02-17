# text = "Python — отличный язык для автоматизации!"
#
#
# print(f'длинна текста  {len(text)}')
# print(f' первый и последний символ {text[0], text[-1]}')
# start_index = text.find("отличный")
# end_index = start_index + len("отличный")
# print(f'слово по срезу "{text[start_index:end_index]}"')
# print(f'найти  слово "отличный {text.find("отличный")}')
# print(f' заменить слово "отличный" на "прекрасный" {text.replace("отличный", "прекрасный")}')
# print(f' проверка начального слова Пайтон и конец автоматизации! {text.startswith("Python") and text.endswith("автоматизации!")}')
# print(f' тест в верхнем регистре {text.upper()}')
# print(f'разделить текст на слова {text.split()} и выделяем третье слово - "{text.split()[2]}"')


# while True:
#     password_word = input("введите пароль: ")
#     errors = []
#
#     if len(password_word) < 8:
#         errors.append("Пароль слишком короткий (минимум 8 символов)")
#
#     has_digit = any(i.isdigit() for i in password_word)
#     if not has_digit:
#         errors.append("добавьте хотя бы одну цифру")
#
#     has_upper = any(i.isupper() for i in password_word)
#     if not has_upper:
#         errors.append("пароль должен содержать хотя бы одну заглавную букву")
#
#     special_chars = "!@#$%^&*"
#     has_special = any(i in special_chars for i in password_word)
#     if not has_special:
#         errors.append(f'пароль должен содержать спецсимвол {special_chars}')
#
#     if errors:
#         print("ошибки в пароле ")
#         for error in errors:
#             print(f' - {error}')
#     else:
#         print("Пароль надежный!")
#         break
#  программа дневник, тренировка записи в файл
# def is_valid_date(date_str: str):
#     """валидация записи даты в нужном формате"""
#     parts = date_str.split('.')
#     if len(parts) != 3:
#         return False
#     day, month, year = parts
#     if not (day.isdigit() and month.isdigit() and year.isdigit()):
#         return False
#     return True
#
# def add_entry():
#     """программа дневник, запись в файл"""
#     print("\n=== НОВАЯ ЗАПИСЬ ===")
#
#     date = input("Введите дату (ДД.ММ.ГГГГ): ")
#     while not is_valid_date(date):
#         print("Неверный формат даты! Используйте ДД.ММ.ГГГГ")
#         date = input("Введите дату (ДД.ММ.ГГГГ): ")
#
#     print("Введите текст записи (для завершения введите пустую строку): ")
#     lines = []
#     while True:
#         line = input()
#         if line == "":  # пустая строка - завершаем ввод
#             break
#         lines.append(line)
#
#     entry = "\n".join(lines)
#
#     # 4. Сохраняем в файл
#     with open('diary.txt', 'a', encoding='utf-8') as file:
#         file.write(f"[{date}]\n")
#         file.write(f"{entry}\n\n")
#
#     print("Запись сохранена!\n")
#
# def view_all_entries():
#     print("просмотр записей в дневнике")
#     try:
#         with open('diary.txt', "r", encoding='utf-8') as file:
#             content = file.read()
#         if not content:
#             print("дневник пуст. добавьте первую запись")
#         else:
#             print(content)
#     except FileNotFoundError:
#         print("Файл дневника не найден сначала добавьте запись!!!!")
#
# def search_by_date():
#     print("поиск по дате")
#
#     date_to_find = input("введите дату для поиска: ")
#     try:
#         with open("diary.txt", "r", encoding='utf-8') as file:
#             content = file.read()
#         if not content:
#             print("дневник пуст")
#             return
#         target = f'[{date_to_find}]'
#         if target in content:
#             print("найдена запись:\n")
#             start = content.find(target)
#             next_date = content.find('[', start + 1)
#             if next_date == -1:
#                 entry = content[start:]
#             else:
#                 entry = content[start:next_date]
#             print(entry.strip())
#         else:
#             print(f'запись за {date_to_find} не найдена')
#     except FileNotFoundError:
#         print('файл дневнина не найден')
#
# def show_statistics():
#     print("СТАТИСТИКА")
#     try:
#         with open('diary.txt', 'r', encoding='utf-8') as file:
#             content = file.read()
#         if not content:
#             print('дневник пуст')
#             return
#         entries_count = content.count('[')
#         total_chars = len(content)
#         lines = content.split('\n')
#         non_empty_lines = [i for i in lines if i.strip()]
#         print(f'количество записей: {entries_count}')
#         print(f'количество символов: {total_chars}')
#         print(f'количество не пустых строк: {non_empty_lines}')
#     except FileNotFoundError:
#         print("Файл дневника не найден")
#
# def main_menu():
#     """главное меню программы чтения записи программы"""
#     while True:
#         print("\n" + "="*30)
#         print("    дневник")
#         print("="*30)
#         print("1. добавить новую запись")
#         print("2. просмотреть все записи")
#         print("3. найти запись по дате")
#         print("4. статистика дневника")
#         print("5. выйти")
#         print("="*30)
#
#         choice = input("выберите действие от 1 до 5:  ")
#         if choice == "1":
#             add_entry()
#         elif choice == "2":
#             view_all_entries()
#         elif choice == "3":
#             search_by_date()
#         elif choice == "4":
#             show_statistics()
#         elif choice == "5":
#             print("завершаю программу, ты хорошо поработал")
#             break
#         else:
#             print("Не верный выбор, вводить надо цифры! от 1 до 5 и ничего больше")
#
#
#
# if __name__ == '__main__':
#     main_menu()
# main_menu()
# search_by_date()
# view_all_entries()
# add_entry()
# show_statistics()


# my_pet = {"type": "cat", "name": "Barsik", "age": 3}
# print(my_pet)


# student = {"name": "Alex", "age": 20, "grade": "A"}
#
# student_grade = student["grade"]
# student_name = student["name"]
#
#
# print(f'Студент {student_name} имеет оценку {student_grade}')

# inventory = {"apples": 50, "bananas": 25, "oranges": 30}
#
#
# status = "Бананы есть в наличии" if "bananas" in inventory else "not"
#
# print(status)

# user_profile = {}
#
# user_profile['first_name']= 'Anna'
# user_profile['city'] = 'Moscow'
# print(user_profile)
# user_profile['city'] = 'Saint Petersburg'
# print(user_profile)
# user_profile['age'] = 28
# print(user_profile)

# book = {"title": "1984", "author": "George Orwell", "year": 1949, "pages": 328}
#
# del book['pages']
# print(book)

# colors = {"red": "красный", "blue": "синий", "green": "зеленый"}
# color_keys = list(colors.keys())
# color_values = list(colors.values())
# color_items = list(colors.items())
# print(color_keys)
# print(color_values)
# print(color_items)

# keys_list = ["model", "year", "color"]
# values_list = ["Toyota Camry", 2022, "blue"]
#
# car = {}
# for i, j in zip(keys_list, values_list):
#     car[i] = j
#
# print(car)
# for i in range(len(keys_list)):
#     key = keys_list[i]
#     value = values_list[i]
#     car[key] = value
#
# print(car)

# if server_response["status"] == "OK":
#     print("статус операции успешный")
# if server_response["code"] != 404:
#     print("Ошибка 404 не найдена в ответе")

# colors = {"red": "красный", "blue": "синий", "green": "зеленый"}
# color_keys = list(colors.keys())
# color_values = list(colors.values())
# color_items = list(colors.items())
# print(color_keys)
# print(color_values)
# print(color_items)

# colors = {"red": "красный", "blue": "синий", "green": "зеленый"}
# color_keys = list(colors.keys())
# color_values = list(colors.values())
# color_items = list(colors.items())
# print(color_keys)
# print(color_values)
# print(color_items)

# for i in range(len(keys_list)):
#     key = keys_list[i]
#     value = values_list[i]
#     car[key] = value

# server_response = {"status": "OK", "code":200, "data":{"user_id":12345}}
#
#
# if "OK" in server_response.values():
#     print(f"статус операции успешный")
# if 404 not in server_response.values():
#     print("статуса 404 нет в списке")
# if 12345 in server_response["data"].values():
#     print("юзер 12345 есть в системе")

# def factorial(n):
#     return 1 if n < 2 else n*factorial(n-1)
# print(factorial(13))

# test_results = ["passed", "failed", "passed", "failed", "passed"]
# filtered_results = [result for result in test_results if result != "failed"]
# filtered_results_join = " ".join(filtered_results)
# print(filtered_results)

# is_passed = False
# get_test_status =  "PASSED" if is_passed else "FAILED"
# print(get_test_status)


# test_dict = {f"key_{i}": f"value_{i}" for i in range(10000000)}
#
# import time
#
#
# start = time.time()
# value = test_dict["key_500000"]
# end = time.time()
# print(f"Time access token: {(end-start)*1000:.6f}mc")
#
# test_list = [f"value_{i}" for i in range(1000000)]
# start = time.time()
#
# for i, item in enumerate(test_list):
#     if i == 500000:
#         break
# end = time.time()
# print(f"time serching in list: {(end - start)*1000:.6f}")


# api_response = {
#     "id": 123,
#     "name": "John Doe",
#     "email": "john@example.com",
#     "is_active": True
# }
#
# # Способ A: Только ключи
# for key in api_response:  # По умолчанию перебираем ключи
#     print(f"Ключ: {key}")

# def read_config_file(config_path: str) -> str:
#     """
#     Чтение конфигурационного файла для тестов
#
#     Args:
#         config_path: путь к файлу конфигурации
#
#     Returns:
#         str: содержимое файла
#     """
#     try:
#         with open(config_path, "r", encoding="utf-8") as config_file:
#             content = config_file.read()  # Читает ВЕСЬ файл как одну строку
#             # Механика: Python читает файл от начала до конца,
#             # сохраняет все в память как строку
#
#         print(f"✅ Конфиг прочитан успешно, размер: {len(content)} символов")
#         return content
#     except FileNotFoundError:
#         print(f"❌ Файл конфигурации не найден: {config_path}")
#         return ""
#     except UnicodeDecodeError:
#         print(f"❌ Ошибка кодировки файла: {config_path}")
#         return ""
#
#
# # Пример использования
# config_content = read_config_file("diary.txt")
# print(f"Первые 100 символов:\n{config_content[:100:3]}...")
#

# # 1. Разные функции-валидаторы (каждая проверяет что-то свое)
# def check_status_200(response):
#     """Проверяет, что статус код равен 200"""
#     return response.get("status_code") == 200  # Возвращает True/False
#
#
# def check_no_empty(response):
#     """Проверяет, что тело ответа не пустое"""
#     return bool(response.get("body"))  # Возвращает True/False
#
#
# def check_heders(response):
#     """Проверяет заголовок Content-Type"""
#     headers = response.get("headers", {})
#     return headers.get("Content-Type") == "application/json"  # True/False
#
#
# # 2. Универсальная функция тестирования
# def start_valid_api(response, validator):
#     """
#     Запускает тест API с ЛЮБЫМ валидатором
#
#     response: словарь с ответом API
#     валидатор: функция, которая знает КАК проверять
#     """
#     print(f"🔍 Запуск проверки: {validator.__name__}")  # Имя функции
#
#     if validator(response):  # Вызываем переданную функцию-валидатор
#         print("   ✅ УСПЕХ")
#         return True
#     else:
#         print("   ❌ ПРОВАЛ")
#         return False
#
#
# # 3. Тестовые данные (имитация ответа API)
# response_api = {
#     "status_code": 200,
#     "body": {"user_id": 123, "name": "Иван"},
#     "headers": {"Content-Type": "application/json"}
# }
#
# # 4. Запускаем тесты с РАЗНЫМИ валидаторами
# print("=== Тестируем API ответ ===")
#
# # Тест 1: Проверяем статус код
# результат1 = start_valid_api(response_api, check_status_200)
# # Внутри: валидатор = проверить_статус_200 → проверить_статус_200(ответ_от_api)
#
# # Тест 2: Проверяем тело ответа
# результат2 = start_valid_api(response_api, check_no_empty)
# # Внутри: валидатор = проверить_тело_не_пустое → проверить_тело_не_пустое(ответ_от_api)
#
# # Тест 3: Проверяем заголовок
# результат3 = start_valid_api(response_api, check_heders)
# # Внутри: валидатор = проверить_заголовок_content_type → ...
#
# # 5. Итог
# print(f"\n📊 Итоги: {результат1 and результат2 and результат3}")

# x = [20, 10, 50]
# y = x
# x = [200, 110, 550]
# print(y[1], end=" ")
# print(x[1])
# def is_palindrome(str):
#     reversed_str = str[::-1]
#     return str == reversed_str
#
# print(is_palindrome("otto"))

arr = [9, 5, 4, 5, 7, 2, 3, 1]

for i in range(len(arr) - 1):
    print(f"Проход {i}: {arr}")  # смотрим массив в начале прохода
    for j in range(len(arr) - i - 1):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]

print("Результат:", arr)
