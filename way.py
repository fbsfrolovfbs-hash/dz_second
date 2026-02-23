print("1. Щкольная зона. (Максимум 20 км.ч.)")
print("2. Трасса. (Максимум 90 км.ч.)")
print("3. Город. (Максимум 60 км.ч.)")
test1 = input("Выберите зону в которой вы ехали: ")
test2 = input("Введите вашу скорость в км.ч.: ")
if test1.isdigit() and test2.isdigit():
    choice = int(test1)
    speed = int(test2)
else:
    print("Читайте внимательнее!")
    exit()
if choice == 1:
    if speed > 20:
        if speed > 60:
            print("Вы лишены прав")
        else:
            print("Высокий штраф")
    else:
        print("Вы молодцы!")
elif choice == 2:
    if speed > 90:
        if speed > 110:
            if speed > 130:
                print("Вы лишены прав")
            else:
                print("Высокий штраф")
        else:
            print("Предупреждение!")
    else:
        print("Вы молодцы!")
elif choice == 3:
    if speed > 60:
        if speed > 80:
            if speed > 100:
                print("Вы лишены прав")
            else:
                print("Высокий штраф")
        else:
            print("Предупреждение!")
    else:
        print("Вы молодцы!")
else:
    print("Вы выбрали не верный маршрут!!!")
