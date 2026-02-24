'''Р”Р°РЅ СЃРїРёСЃРѕРє С‡РёСЃРµР». Р’ СЃРїРёСЃРєРµ РІСЃРµ СЌР»РµРјРµРЅС‚С‹ СЂР°Р·Р»РёС‡РЅС‹. РџРѕРјРµРЅСЏР№С‚Рµ РјРµСЃС‚Р°РјРё РјРёРЅРёРјР°Р»СЊРЅС‹Р№ Рё РјР°РєСЃРёРјР°Р»СЊРЅС‹Р№ СЌР»РµРјРµРЅС‚ СЌС‚РѕРіРѕ СЃРїРёСЃРєР°.'''
list_of_numbers = []

'''Дан список чисел. В списке все элементы
различны. Поменяйте местами минимальный и максимальный элемент этого списка.'''

while True:
    try:
        list_length = int(input("enter length of the list "))
        if list_length <= 1:
            print("too small")
            continue
        break
    except:
        print("try again")

print("enter elements of the list ")

while list_length != 0:
    while True:
        try:
            list_element = float(input())
            break
        except:
            print("try again")

    if list_element in list_of_numbers:
        print("try again")
        continue
    else:
        list_length -= 1

    list_of_numbers.append(list_element)

print("your list:")
print(list_of_numbers)

index_of_min = list_of_numbers.index(min(list_of_numbers))
index_of_max = list_of_numbers.index(max(list_of_numbers))

list_of_numbers[index_of_min], list_of_numbers[index_of_max] = list_of_numbers[index_of_max], list_of_numbers[index_of_min]

print("new list:")
print(list_of_numbers)

