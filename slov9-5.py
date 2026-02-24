'''Напишите программу, которая принимает на вход строку, и отслеживает,
сколько раз каждый символ уже встречался. Количество повторов добавляется
к символам с помощью постфикса формата _n'''

while True:
    try:
        string = input("enter string ")
        if string == "":
            print("try again")
            continue
        break
    except:
        print("try again")

dictionary = {}

print("occurrence of each character:")

for i in string:
    if i in dictionary.keys():
        dictionary[i] += 1
    else:
        dictionary[i] = 1

for i in dictionary.keys():
    print(f'{i}_{dictionary[i]}')
