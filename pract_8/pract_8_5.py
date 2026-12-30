count = 0
total_age = 0
min_age = 1000
max_age = -1
while True:
    age_input = input('Введите возраст(0 - завершить): ')
    if not(age_input.isdigit()):
        print(' Некорректный ввод, пропускаем ')
        continue
    age = int(age_input)
    if age == 0:
        break
    if age < 14 or age > 100:
        print(' Некорректный ввод, пропускаем ')
        continue
    count += 1
    total_age += age
    if age < min_age:
        min_age = age
    if age > max_age:
        max_age = age
if count > 0:
    average_age = round(total_age / count, 1)
    print('Опрошено: ', count)
    print('Средний возраст: ', average_age)
    print('Младший: ' , min_age ,', ' , 'старший: ', max_age)
else:
    print('Опрошенных нет')
