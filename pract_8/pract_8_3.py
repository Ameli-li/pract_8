
number_of_books = 0
while True:
    books_name = input('Enter book name or stop for the end/Введите книгу или стоп для завершения: ').lower()
    if books_name == 'stop' or books_name == 'стоп':
        break
    number_of_books += 1
if number_of_books == 0:
    print('В списке нет книг')
elif number_of_books == 1:
    print('В списке ', number_of_books,' книга')
elif number_of_books > 1 and number_of_books < 5:
    print('В списке ', number_of_books, 'книги')
else:
    print('В списке ', number_of_books ,' книг')