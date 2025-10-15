# import random

# n = 0 
# random_number = random.randint(1,10000)
# print(random_number)
# while True:
#     n+= 1
#     print(n)
#     if n == random_number:
#         break

# функция

# def hello():
#     print("hello world")
# hello()

# def calc(num1,num2):
#     print(num1+num2)

# calc(1,122)


# def chet(num: int = 2):
#     if num % 2 ==0:
#         print(num, "Четный")
#     else:
#         print(num,"Нечетный")

# chet(0)

# def hello():
#     return "Hello Ge"

# print(hello())


# def gpt():
#     num1 = int(input("введите первое число"))
#     print("1.сложение")
#     print("2.вычитание")
#     print("3.умножение")
#     print("4.деление")
#     job  = input("введите действие ")
#     num2 = int(input("введите второе число"))
#     if job == 1:
#         print(num1+num2)
#     elif job == 2:
#         print(num1-num2)
#     elif job == 3:
#         print(num1*num2)
#     elif job == 4 or job == "/":
#         print(num1 / num2)
#     else:
#         print("вы не правильно ввели действие")





# num1 = int(input("введите первое число"))
# print("1.сложение")
# print("2.вычитание")
# print("3.умножение")
# print("4.вычитание")
# job  = int(input("введите действие "))
# num2 = int(input("введите второе число"))

# gpt(num1,job,num2)


# numbers = [1, 2, 3, 4, 5, 6]

# total = 0

# for number in numbers:
#     if number % 2 == 0:  # проверяем, чётное ли число
#         total += 1       # увеличиваем счётчик на 1

# print(total)


# def word(sos):
#     return sos == sos[::-1]
# print(word("2112"))

def word(text):
    book = "a,e,y,u,i,o,у,е.ы.а.о,э,я,и,ю"
    count = 0
    for book in word:
        if book in word:
            count+=1
    return count
    
word = input(" ")
print("колво гласных",word())



