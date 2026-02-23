test = input("Write a number: ")
if test.isdigit():
    number = int(test)
else:
    print("Читайте внимательнее!")
    exit()
print(number%10)