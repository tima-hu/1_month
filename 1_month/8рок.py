     
# try :
#     number = int(input("введите число "))
#     result = 10 / number
#     print(result)
# except ValueError:
#     print("Ошибка:вы ввели не число")
# except ZeroDivisionError:
#     print("на ноль делить нельзя")

# lambda

# def result_number(x):
#     return x * 2
# print(result_number)


# add = lambda a , b :a + b 
# print(add(10,10))
 
# words = ["кот в сапогах","слоник","тигр"]
# sort = sorted(words,key = lambda word: len(word))
# print(sort)

# numbers = [1,2,3,4,5,6,77,8,9]
# result = list(filter(lambda x: x % 2 == 0,numbers )) 
# print(result)

# students = [
#     {"name": "Анна", "age": 22, "grade": 90},
#     {"name": "Борис", "age": 20, "grade": 75},
#     {"name": "Виктор", "age": 23, "grade": 82},
#     {"name": "Галя", "age": 19, "grade": 95},
#     {"name": "Дима", "age": 21, "grade": 70},
# ]
# sorter_grade = sorted(students,key=lambda student: student["grade"])
# print("сортировка по оценке ")
# for s in sorter_grade:
#     print(s)

# names = list(map(lambda s:s['name'].upper(),students))
# print(names)

# format = list(map(lambda s:f'{s["name"]} ({s["age"]} - лет) {s["grade"]} баллов',students))
# for form in format:
#     print(form)

# with open("text.txt", 'w' , 'encoding='utf-8')

