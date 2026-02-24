'''Даны результаты переписи населения.  Получить фамилии, имена и подсчитать
общее число жителей, родившихся после 1990 года.'''

population_census_file = open("perepis.txt")
population_census = {}
wrong_string = 0

line = population_census_file.readline()


while line:
    try:
        name, surname, year = line.split()
        year = int(year)
    except ValueError:
        line = population_census_file.readline()
        wrong_string += 1
        continue

    population_census[name + " " + surname] = year
    line = population_census_file.readline()

population_census_file.close()


for item in population_census:
    print(item, population_census[item])

print(f"\ntotal number of people: {len(population_census)}")
print(f"wrong strings: {wrong_string}")

print("\npeople, who were born after 1990\n")
amount_of_people = 0

for item in population_census:
    if int(population_census[item]) > 1990:
        print(item, population_census[item])
        amount_of_people += 1

print(f"\nnumber of people, who were born after 1990: {amount_of_people}")
