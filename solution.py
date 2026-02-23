test1 = input("Введите массу первого раствора: ")
test2 = input("Введите концентрацию первого раствора в процоентах: ")
test3 = input("Введите массу второго раствора: ")
test4 = input("Введите концентрацию второго раствора в процоентах: ")
if test1.isdigit():
     first_mass = int(test1)
else:
    print("Читайте внимательнее!")
    exit()
if test2.isdigit():
    first_con = int(test2)
else:
    print("Читайте внимательнее!")
    exit()
if test3.isdigit():
    second_mass = int(test3)
else:
    print("Читайте внимательнее!")
    exit()
if test4.isdigit():
    second_con = int(test4)
else:
    print("Читайте внимательнее!")
    exit()
print("Конечная масса: ", first_mass + second_mass)
print("Конечная концентрация: ", (first_mass * first_con /100 + second_mass * second_con /100)/(first_mass+second_mass)*100)