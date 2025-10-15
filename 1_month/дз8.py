def to_int(user_input):
    try:
        return int(user_input)
    except ValueError:
        print("Ошибка: вы ввели не целое число.")
        return None

user_input = input("Введите число, на которое нужно разделить 100: ")

number = to_int(user_input)

if number is not None:
    try:
        result = 100 / number
        print("Результат деления: ", result)
    except ZeroDivisionError:
        print("Ошибка: на ноль делить нельзя!")
