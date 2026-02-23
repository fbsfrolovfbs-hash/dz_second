import math

test1_1= input("Введите радиус первой планеты в млн.км.: ")
test1 = test1_1.split(".")
test2_1 = input("Введите орбитальную скорость первой планеты в км.ч.: ")
test2 = test2_1.split(".")
test3_1 = input("Введите радиус второй планеты в млн.км.: ")
test3 = test3_1.split(".")
test4_1 = input("Введите орбитальную скорость второй планеты в км.ч.: ")
test4 = test4_1.split(".")
if test1[0].isdigit():
    if len(test1) == 1:
        first_r = float(test1_1)
    else:
        if test1[1].isdigit():
            first_r = float(test1_1)
        else:
            print("Учитесь читать мне надоело делать проверки !!!")
            exit()
else:
    print("Читайте внимательнее!")
    exit()
if test2[0].isdigit():
    if len(test2) == 1:
        first_s = float(test2_1)
    else:
        if test2[1].isdigit():
            first_s = float(test2_1)
        else:
            print("Учитесь читать мне надоело делать проверки !!!")
            exit()
else:
    print("Читайте внимательнее!")
    exit()
if test3[0].isdigit():
    if len(test3) == 1:
        second_r = float(test3_1)
    else:
        if test3[1].isdigit():
            second_r = float(test3_1)
        else:
            print("Учитесь читать мне надоело делать проверки !!!")
            exit()
else:
    print("Читайте внимательнее!")
    exit()
if test4[0].isdigit():
    if len(test4) == 1:
        second_s = float(test4_1)
    else:
        if test4[1].isdigit():
            second_s = float(test4_1)
        else:
            print("Учитесь читать мне надоело делать проверки !!!")
            exit()
else:
    print("Читайте внимательнее!")
    exit()
l_first = 2 * math.pi * first_r / first_s
l_second = 2 * math.pi * second_r / second_s
print("Длинна года на первой планете: ",l_first)
print("Длинна года на второй планете: ",l_second)
if bool(l_first > l_second):
    print("Правда, длинна года на первой планете больше чем на второй")
else:
    print("Не правда, длинна года на первой планете меньше чем на второй")