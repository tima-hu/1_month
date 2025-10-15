# print("привет искендер")

# print("hello geeks")

# print(50+50)
# (8*0)
# print(6/7) # на ноль делить нельзя
# print(3**3) # возведение в степень

# print(10 == 10) # выводи то же самое но только true
# print(90>80) # при сравнении  всегда выходит true или false
# print(90<80) # выводит это правильно или нет folse
# print( 5 != 2) # отрицание равенства 
# print(5>=5) # меньше либо равно 
# print(2<=3) # больше либо равно

# num = 10 
# print(num)

# x=10
# y=5

# print(x+y)
# print(x-y)
# print(x*y)
# print(x/y)

# a = 10
# b = 11 
# c = 11
# print(a+b*c)
# print(b-a/b)
# print(c+b/a)

# num_1 = 10
# print(num_1)

# number = "geeks"
# print(number)

#name = "Искендер"
#print(name)

#text = "hello world"
#print(text)

# нужен для того стобы запрашивать

# name = input("введите свое имя ")
# print("hello",name)

# a = int(input("введите первое число "))
# b = int(input("введите второе число "))
# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)











# name = input("введите имя: ")
# age = int(input("введите возраст: "))
# email = input("введите email: ")
# phonenumber = input("введите номер телефона: ")
# region = input("введите регион: ")
# print(f"""
# Имя: {name}
# Возраст: {age} лет 
# Email: {email}
# Номер телефона: {phonenumber}
# Регион: {region}
# """)




# name = "санжар"
# age = 13
# phonenamber = "0508121724"
# email = "sanzharmamatkarimov8@gmail.com"
# print (f""" {name} {age} {phonenamber} {email}""")

while True:
    num1 = input("введите первое число: ")
    num2 = input("введите второе число: ")
    opiration = int(input("введите операцию (1 +, 2 -, 3 *, 4 /): "))
    if opiration == 1:
        print(int(num1) + int(num2))
    elif opiration == 2:
        print(int(num1) - int(num2))
    elif opiration == 3:
        print(int(num2) * int(num1))
    elif opiration == 4:
        if num2 == "0":
            print("на ноль делить нельзя")
        else:
            print(int(num1) / int(num2))
    else:
        print("неверная операция")



