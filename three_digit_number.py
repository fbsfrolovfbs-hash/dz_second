test1 = input("Введите трехзначное число: ")
if test1.isdigit():
    number = int(test1)
else:
    print("Читайте внимательнее!")
    exit()
first_digit = number // 100
print("Число сотен ", first_digit)
print("Число десятков ", number // 10 - first_digit * 10)
print("Число единиц ", number - (number // 10) * 10)
