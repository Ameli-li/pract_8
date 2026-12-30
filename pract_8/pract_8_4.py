text = input('Введите цитату: ')
total_chars = 0
vowels_count = 0
for char in text:
     total_chars += 1
     if char in 'aeiouёуеыаоэяию':
         vowels_count += 1
print('Символов: ', total_chars)
print('Гласных: ', vowels_count)