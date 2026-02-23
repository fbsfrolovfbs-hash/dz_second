import math

test1_1 = input("Введите a: ")
test1 = test1_1.split(".")
test2_1 = float(input("Введите b: "))
test2 = test2_1.split(".")
test3_1 = float(input("Введите x: "))
test3 = test3_1.split(".")
if test1[0].isdigit():
    if len(test1) == 1:
        a = float(test1_1)
    else:
        if test1[1].isdigit():
            a = float(test1_1)
        else:
            print("Учитесь читать мне надоело делать проверки !!!")
            exit()
else:
    print("Читайте внимательнее!")
    exit()
if test2[0].isdigit():
    if len(test2) == 1:
        b = float(test2_1)
    else:
        if test2[1].isdigit():
            b = float(test2_1)
        else:
            print("Учитесь читать мне надоело делать проверки !!!")
            exit()
else:
    print("Читайте внимательнее!")
    exit()
if test3[0].isdigit():
    if len(test3) == 1:
        x = float(test3_1)
    else:
        if test3[1].isdigit():
            x = float(test3_1)
        else:
            print("Учитесь читать мне надоело делать проверки !!!")
            exit()
else:
    print("Читайте внимательнее!")
    exit()
first = a ** 2 / 3 + (a ** 2 + 4) / b + math.sqrt(a ** 2 + 4) / 4 + math.sqrt((a ** 2 + 4) ** 3) / 4
second = math.cos(x) + math.sin(x)
third = math.pow((math.cos(x ** 2)) ** 2 + (math.sin(2 * x - 1)) ** 2, 1 / 3)
fourth = 5 * x + 3 * (x ** 2) * math.sqrt(1 + math.sin(x) ** 2)
print("Первое: ", first)
print("Второе: ", second)
print("Третье: ", third)
print("Четвертое", fourth)
