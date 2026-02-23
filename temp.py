test1 = input("Введите температуру в цельсиях: ")
test = test1.split(".")
if test[0].isdigit():
    if len(test) == 1:
        temp_c = float(test1)
    else:
        if test[1].isdigit():
            temp_c = float(test1)
        else:
            print("Учитесь читать мне надоело делать проверки !!!")
            exit()
else:
    print("Читайте внимательнее!")
    exit()
print("В фаренгейтах: ", temp_c * 9 / 5 + 32)