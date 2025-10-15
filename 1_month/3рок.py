# индексы; системы
# it = "Backend"
#       0123456

# print(it[0])
# print(it[4])
# print(it[2])
# print(it[4] + it[2] + it[4]) # использование арифметических операций
# print(it[0:4])  # до какогото элемента включая его 

# list - списки

# integer = 5
# string = "Geeks"
# boolean = True
# float1 = 23.1

# cars = [1, 2.3, "Geeks", True]
# print(type(cars))


# name1 = "aslan"
# mame2 = "islam"
# name3 = "beka" 
# names = ["adlan","islam","beka"]

# names.append("asylbek") # добавление элемента в конец списка 
# print(names)

# names.remove("Aslan") # удаление по названию
# print(names)

# names.pop(1) # удаление по индексу
# print(names)

# names.insert(0, "askhat")
# print(names)
# names[0]="askhat" # переназначение элемента
# print(names)

cities = ["bishkek","osh","naryn","tokmok"]
print(cities[0:2])
print(cities[2:1:1])
# cities.sort() # сортировка по алфавиту
# print(cities)
# print(cities[::-1]) # преворачивает от конца к началу
# cities.reverse() # переворот списка (с методом)
# print(cities)


# numbers = [10,20.30,40,50,60,70,80,90]
# del numbers[0:3:2]
# print(max(numbers))
# print(min(numbers))
# print(sum(numbers))
# print(numbers.count(50)) # кол-во встречаемых эдементов 
# print(numbers.index(70)) # показывает номер(индексом) под которым находится элемент


# contacts = ["Aslan"]
# name = input("введите имя контакта").title
# if name in contacts:
#     print("контакт",name,"найден")
# else:
#     print("контак",name,"не найден")


# contacts = []
# while True: # Бесконечный цикл
#     commads = input("1 - посмотреть контакты, 2 - добавить контакты, 3 - удалить контакты, 4 - обновить контакты: ")
#     if commads == "1":
#         print(contacts)
#     elif commads == "2":
#         add_contact = input("Кого хотите добавить?: ").title()
#         if add_contact in contacts:
#             print("Контакт с таким именем уже существует!")
#         else:
#             contacts.append(add_contact)
#             print("Контакт успешно добавлен!")
#     elif commads == "3":
#         delete_conact = input("Кого хотите удалить?: ").title()
#         if delete_conact in contacts:
#             contacts.remove(delete_conact)
#             print("Контакт успешно удален!")
#         else:
#             print("Контакт не найден!")
#     elif commads == "4":
#         update_contact =input("Кого хотите обновить?: ").title()
#         if update_contact in contacts:
#             new_contact = input("Новое имя: ").title()
#             contacts[contacts.index(update_contact)] = new_contact
#             print("Успешно обновлен!")
#         else:
#             print("Контакт не найден!")
