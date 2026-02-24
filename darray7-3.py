'''Задана матрица A размерности n x n. Определить минимальный элемент среди
элементов матрицы, расположенных выше побочной диагонали.'''

import numpy
import random

while True:
    try:
        n_matrix_length = int(input("enter length of matrix's side "))
        if n_matrix_length < 2:
            print("try again")
            continue
        break
    except:
        print("try again")

print("how would you like to fill the matrix?")
print("1 - randomly\n2 - manually")

while True:
    try:
        fill = int(input())
        if fill != 1 and fill != 2:
            print("try again")
            continue
        break
    except:
        print("try again")

match fill:
    case 1:
        matrix = numpy.random.randint(-100, 100, size = (n_matrix_length, n_matrix_length))
    case 2:
        print("fill the matrix with numbers: ")
        matrix = numpy.zeros((n_matrix_length, n_matrix_length))
        for i in range(n_matrix_length):
            for j in range(n_matrix_length):
                while True:
                    try:
                        element = float(input())
                        break
                    except:
                        print("try again")
                matrix[i][j] = element

run_elements = n_matrix_length - 1
min_matrix = 10000000

print("elements above the secondary diagonal")

for i in range(n_matrix_length - 1):
    for j in range(run_elements):
        min_matrix = min(min_matrix, matrix[i][j])
        print(matrix[i][j], end = " ")
    print("\n")
    run_elements -= 1

print("your matrix")

for row in matrix:
    print(' '.join(map(str, row)))

print("minimal value above the secondary diagonal -", min_matrix)

print("minimal value above the secondary diagonal -", min_matrix)
