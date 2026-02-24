'''Имеются сведения о книгах, содержащихся в библиотеке. Сведения о каждой из
книг — это фамилия автора, название и год издания.
а) Получить название книг данного автора, изданных с 1960 года.
б) Определить, имеется ли книга, содержащая в своем название слово «информатика».
Вывести сведения обо всех таких книгах.
в) Вывести сведения о книгах, которые имеют несколько изданий (автор и названия''' повторяются, а годы издания разные).

library_data_file = open("library.txt")
library_data = []
wrong_strings = 0

line = library_data_file.readline()

while line:
    if len(list(line.split())) < 3:
        wrong_strings += 1
        line = library_data_file.readline()
        continue

    try:
        int(list(line.split())[-1])
    except:
        wrong_strings += 1
        line = library_data_file.readline()
        continue

    library_data.append(line)
    line = library_data_file.readline()
library_data_file.close()

print("LIBRARY DATA:\n")
print(f"WRONG STRINGS: {wrong_strings}\n")

for book in library_data:
    print(book)

authors = []
names = []
years = []

for book in library_data:
    data = book.split()
    authors.append(data.pop(0))
    years.append(data.pop(-1))
    names.append(" ".join(data))

print("\n\nENTER AUTHOR NAME:\n")

while True:
    try:
        author = input()
        if author not in authors:
            print("this author doesnt exist")
            continue
        break
    except:
        print("try again")

print(f"\nbook published by {author} after 1960\n")
book_not_exist = True

for i in range(len(names)):
    if authors[i] == author and int(years[i]) >= 1960:
        book_not_exist = False
        print(names[i], " ", years[i])

if book_not_exist:
    print("This author havent published books after 1960")

print("\n\nBOOKS WITH INFORMATICS IN NAME:\n")

for i in range(len(names)):
    if "Informatics" in names[i]:
        print(library_data[i])

print("\n\nBOOKS AND THEIR NUMBER OF PUBLICATIONS:\n")

publications = {}

for name in names:
    if name in publications:
        publications[name] += 1
    else:
        publications[name] = 1

for name in publications:
    book_index = names.index(name)
    print(f"{authors[book_index]} {names[book_index]} has {publications[name]}",  "publications" if (publications[name] > 1) else "publication", end = " ")
    if publications[name] > 1:
        for i in range(book_index, len(years)):
            if names[i] == names[book_index]:
                print(years[i], end = " ")
    else:
        print(years[book_index], end = " ")
    print("\n")

