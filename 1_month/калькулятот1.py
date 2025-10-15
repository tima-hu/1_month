import math

print("Добро пожаловать в калькулятор!")
print("1. Сложение")
print("2. Вычитание")
print("3. Умножение")
print("4. Деление")
print("5. Сравнение")
print("6. Возведение в степень")
print("7. Извлечение корня")
print("8. Решение уравнения")
print("9. Логарифм")
print("10. Тригонометрия")

c = int(input("Введите номер действия: "))

if c == 1:
    a = float(input("Введите первое число: "))
    b = float(input("Введите второе число: "))
    print("Результат:", a + b)

elif c == 2:
    a = float(input("Введите первое число: "))
    b = float(input("Введите второе число: "))
    print("Результат:", a - b)

elif c == 3:
    a = float(input("Введите первое число: "))
    b = float(input("Введите второе число: "))
    print("Результат:", a * b)

elif c == 4:
    a = float(input("Введите делимое: "))
    b = float(input("Введите делитель: "))
    if b != 0:
        print("Результат:", a / b)
    else:
        print("Ошибка: деление на ноль")

elif c == 5:
    a = float(input("Введите первое число: "))
    b = float(input("Введите второе число: "))
    if a > b:
        print("Число", a, "больше", b)
    elif a == b:
        print("Числа равны")
    else:
        print("Число", b, "больше", a)

elif c == 6:
    a = float(input("Введите число: "))
    b = float(input("Введите степень: "))
    print("Результат:", a ** b)

elif c == 7:
    a = float(input("Введите число: "))
    b = float(input("Введите степень корня: "))
    if b == 0:
        print("Ошибка: степень корня не может быть 0")
    else:
        print("Результат:", a ** (1 / b))

elif c == 8:
    print("1. Квадратное уравнение")
    print("2. Биквадратное уравнение")
    print("3. Линейное уравнение")
    q = int(input("Выберите тип уравнения: "))

    if q == 1:
        a = float(input("Коэффициент A: "))
        b = float(input("Коэффициент B: "))
        c = float(input("Коэффициент C: "))
        D = b**2 - 4*a*c
        if D < 0:
            print("Нет корней")
        elif D == 0:
            x = -b / (2 * a)
            print("Один корень: x =", x)
        else:
            x1 = (-b + math.sqrt(D)) / (2 * a)
            x2 = (-b - math.sqrt(D)) / (2 * a)
            print("Два корня: x1 =", x1, ", x2 =", x2)

    elif q == 2:
        a = float(input("Коэффициент A: "))
        b = float(input("Коэффициент B: "))
        c = float(input("Коэффициент C: "))
        D = b**2 - 4*a*c
        if D < 0:
            print("Нет действительных решений")
        else:
            y1 = (-b + math.sqrt(D)) / (2 * a)
            y2 = (-b - math.sqrt(D)) / (2 * a)
            for y in (y1, y2):
                if y > 0:
                    x1 = math.sqrt(y)
                    x2 = -math.sqrt(y)
                    print("x =", x1, "и", x2)
                elif y == 0:
                    print("x = 0")
                else:
                    print("Нет действительных корней из", y)

    elif q == 3:
        a = float(input("Введите выражение до знака '=': "))
        b = float(input("Введите выражение после знака '=': "))
        c = float(input("Введите коэффициент x: "))
        if c != 0:
            x = (a - b) / c
            print("x =", x)
        else:
            print("Ошибка: деление на 0 (коэффициент x не может быть 0)")

elif c == 9:
    x = float(input("Введите число: "))
    base = float(input("Введите основание логарифма (например, 10 или 2.718): "))
    if x > 0 and base > 0 and base != 1:
        print("Результат:", math.log(x, base))
    else:
        print("Ошибка: логарифм определён только для положительных чисел и основания ≠ 1")

elif c == 10:
    print("1. синус")
    print("2. арксинус")
    print("3. косинус")
    print("4. арккосинус")
    print("5. тангенс")
    print("6. арктангенс")
    print("7. котангенс")
    print("8. арккотангенс")

    trig = int(input("Выберите номер тригонометрической функции: "))

    if trig in [1, 3, 5, 7]:
        angle_deg = float(input("Введите угол в градусах: "))
        angle_rad = math.radians(angle_deg)

    if trig == 1:
        print("sin(", angle_deg, ") =", math.sin(angle_rad))
    elif trig == 2:
        x = float(input("Введите значение от -1 до 1: "))
        if -1 <= x <= 1:
            result = math.degrees(math.asin(x))
            print("arcsin(", x, ") =", result, "градусов")
        else:
            print("Ошибка: значение вне допустимого диапазона")
    elif trig == 3:
        print("cos(", angle_deg, ") =", math.cos(angle_rad))
    elif trig == 4:
        x = float(input("Введите значение от -1 до 1: "))
        if -1 <= x <= 1:
            result = math.degrees(math.acos(x))
            print("arccos(", x, ") =", result, "градусов")
        else:
            print("Ошибка: значение вне допустимого диапазона")
    elif trig == 5:
        print("tan(", angle_deg, ") =", math.tan(angle_rad))
    elif trig == 6:
        x = float(input("Введите значение: "))
        result = math.degrees(math.atan(x))
        print("arctan(", x, ") =", result, "градусов")
    elif trig == 7:
        if math.tan(angle_rad) == 0:
            print("Ошибка: тангенс = 0, котангенс не определён")
        else:
            print("cot(", angle_deg, ") =", 1 / math.tan(angle_rad))
    elif trig == 8:
        x = float(input("Введите значение: "))
        if x == 0:
            print("Ошибка: арккотангенс не определён при x = 0")
        else:
            result = math.degrees(math.atan(1 / x))
            print("arccot(", x, ") =", result, "градусов")
    else:
        print("Неверный выбор функции")

else:
    print("Неверный выбор пункта меню.")

