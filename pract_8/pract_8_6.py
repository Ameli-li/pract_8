years = []
while True:
    user_input = input('Введите год или конец: ')
    if user_input.lower() == 'конец':
        break
    check = user_input.lstrip('-')
    if not check.isdigit() or check == '':
        print('Некорректный ввод, пропущено.')
        continue
    year = int(user_input)
    if year == 0:
        print('Некорректный ввод, пропущено.')
        continue
    years.append(year)
bc_count = 0
ad_count = 0
min_year = 10000000
max_year = -10000000
for year in years:
    if year < 0:
        bc_count += 1
    elif year > 0:
        ad_count += 1
    if year < min_year:
        min_year = year
    if year > max_year:
        max_year = year
print('Всего событий:', len(years))
print('До н. э.:', bc_count, ', Н. э.:', ad_count)
print('Самый ранний год:', min_year, ', самый поздний:', max_year)
years.sort()
roman_values = [(1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),(100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),(10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')]
print('События по порядку:')
for year in years:
    century = (abs(year) - 1) // 100 + 1
    if year < 0:
        era = 'до н. э.'
    else:
        era = 'н. э.'
    roman = ''
    n = century
    for value, numeral in roman_values:
        while n >= value:
            roman += numeral
            n -= value
    print(year, '—', roman, 'век', era)