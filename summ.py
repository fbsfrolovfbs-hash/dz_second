test1 = input("Введите трехзначное число: ")
if test1.isdigit():
    number = int(test1)
else:
    print("Читайте внимательнее!")
    exit()
first_digit = number // 100
second_digit = (number - first_digit * 100) // 10
third_digit = number - second_digit * 10 - first_digit * 100
print("Ответ:", first_digit + second_digit + third_digit)
