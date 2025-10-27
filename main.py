from functools import reduce

people = [
    {"name": "Анна", "age": 19, "hobby": "рисование", "salary": 40000},
    {"name": "Илья", "age": 32, "hobby": "спорт", "salary": 85000},
    {"name": "Катя", "age": 24, "hobby": "фото", "salary": 60000},
    {"name": "Даня", "age": 17, "hobby": "игры", "salary": 0},
    {"name": "Олег", "age": 45, "hobby": "рыбалка", "salary": 120000},
    {"name": "Вика", "age": 28, "hobby": "чтение", "salary": 70000}
]

# Выберите всех, кто старше 25 лет.
print(list(filter(lambda x: x['age'] > 25, people)))

# Отфильтруйте тех, у кого зарплата выше 50 000.
print(list(filter(lambda x: x['salary'] > 50000, people)))

# Создайте новый список людей, у которых хобби начинается на букву “р”.
print(list(filter(lambda x: x['hobby'][0] == 'р', people)))

# Получите список всех имён.
print(list(map(lambda x: x['name'], people)))

# Увеличьте зарплату каждого на 10% (в новом списке).
print(list(map(lambda x: {**x, 'salary': x['salary'] * 1.1}, people)))

# Сделайте список строк вида "Имя: Возраст лет".
print(list(map(lambda x: f'{x["name"]} ({x["age"]})', people)))

# Найдите суммарную зарплату всех людей.
print(reduce(lambda x, y: x + y['salary'], people, 0))

# Найдите средний возраст с помощью reduce.
print(reduce(lambda x, y: x + y['age'], people, 0) / len(people))

# Найдите имя человека с максимальной зарплатой (через reduce, без max()).
print(reduce(lambda x, y: y if y['salary'] > x['salary'] else x, people))

# Отсортируйте людей по возрасту.
print(sorted(people, key=lambda x: x['age']))

# Отсортируйте по длине хобби.
print(sorted(people, key=lambda x: len(x['hobby'])))

# Сделайте новую структуру данных: список из кортежей (имя, количество букв в имени).
print(list(map(lambda x: (x['name'], len(x['name'])), people)))

# Напишите одну строку кода, которая возвращает имена всех людей старше 20 лет с зарплатой больше 50 000 и хобби длиннее 4 символов.
print(list(filter(lambda x: x['name'], filter(lambda x: x['age'] > 20 and x['salary'] > 50000 and len(x['hobby']) > 4, people))))
