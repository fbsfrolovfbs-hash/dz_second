test = input("Сколько секунд: ")
if test.isdigit():
    time = int(test)
else:
    print("Читайте внимательнее!")
    exit()
hour, time = divmod(time, 3600)
minutes, seconds = divmod(time, 60)
print("Столько часов: " + str(hour))
print("Столько минут: " + str(minutes))
print("Столько секунд: " + str(seconds))
