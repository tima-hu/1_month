# for i in range(1,11):
#     print(i)

# for i in range(1,6):
#     print(i**2)

# a = "Привет"
# for i in a:
#     print(i)


# films = [" ","Мстители","Человек паук","Халк","Тор","Хищник"]
# for i, films in enumerate(films):
#     print(i,films)

# films = ["Матрица","Начало","Инетерстеллар","Аватар","Дюна"]
# ratings = [9, 8, 10, 7, 8]
# for i, film in enumerate(films, start = 1):
#     rating = ratings[i - 1]
#     if rating >= 9:
#         print(f"{i}. {film} — Оценка: {rating} (рекомендуется)")
#     else:
#         print(f"{i}. {film} — Оценка: {rating}")

# users = ["Айбек", "Алина", "Максат", "Жанна", "Азамат"]
# passwords = ["1234", "qwerty", "pass2024", "admin", "Azamat123"]
# for i,user in enumerate(users):
#     password = passwords[i -1]
#     if len(password)<6:
#         print(f"Пользователь: {user} - Пароль: {password}(не неадежный пароль)")
#     else:
#         print(f"Пользователь: {user} - Пароль:{password}")

# students = [
#     {"имя": "Айбек", "математика": 80, "физика": 70},
#     {"имя": "Алина", "математика": 95, "физика": 85},
#     {"имя": "Максат", "математика": 40, "физика": 55},
#     {"имя": "Жанна", "математика": 75, "физика": 60}
# ]

# # Счётчики
# total_math = 0
# total_physics = 0
# passed_both = 0

# # Перебор учеников
# for student in students:
#     name = student["имя"]
#     math = student["математика"]
#     physics = student["физика"]

#     print(f"{name} — Математика: {math}, Физика: {physics}")

#     total_math += math
#     total_physics += physics

#     if math >= 60 and physics >= 60:
#         passed_both += 1

# # Средние баллы
# average_math = total_math / len(students)
# average_physics = total_physics / len(students)

# # Итоги
# print("\nСдали оба предмета:", passed_both)
# print("Средний балл по математике:", round(average_math, 1))
# print("Средний балл по физике:", round(average_physics, 1))


