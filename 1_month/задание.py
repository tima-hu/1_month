import random 
num3 = 0
while True:    
    # secret = int(input("загадайте число от 1 до 10: "))
    # number = random.randint(1,10)
    # num3 += 1
    # if secret > number :
    #     print("вы не угадали попробуйте еще раз: ")
    #     print("ваше число меньше моего ","колво папыток: ",num3)
    # elif secret < number:
    #     print("вы не угодали мое число больше вашего","колво попыток: ",num3)
    # elif secret == number:
    #     print("вы угодали число!!!!!! ","колво попыток: ",num3)
    #     break
    # else:
    #     print("вы ввели не число ","колво попыток: ",num3)


        num1 = random.randint(1,10000)
        num2 = random.randint(1,10000)
        num3 += 1
        if num1 == num2:
            print("урааааааа!!!!!!!! получилось!!!!!!  нас ", num1, "который равен ",num2)
            print("кол-во попыток = ",num3)
            break
        else:
            print("число",num1,"не равен ",num2) 