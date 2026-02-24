'''Поменять максимальный элемент матрицы B размерности N x M с его первым
элементом, а минимальный - с последним. В матрице только один максимальный
и один минимальный элемент'''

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

while True:
    try:
        m_matrix_length = int(input("enter length of matrix's side "))
        if m_matrix_length < 2:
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
        matrix = numpy.random.randint(-100, 100, size = (n_matrix_length, m_matrix_length))
    case 2:
        print("fill the matrix with numbers: ")
        matrix = numpy.zeros((n_matrix_length, m_matrix_length))
        for i in range(n_matrix_length):
            for j in range(m_matrix_length):
                while True:
                    try:
                        element = float(input())
                        break
                    except:
                        print("try again")
                matrix[i][j] = element
                

print("your matrix: ")
for row in matrix:
    print(' '.join(map(str, row)))

maximum_val = numpy.argmax(matrix)
matrix[maximum_val // m_matrix_length][maximum_val % m_matrix_length], matrix[0][0] = matrix[0][0], matrix[maximum_val // m_matrix_length][maximum_val % m_matrix_length]

minimum_val = numpy.argmin(matrix)
matrix[minimum_val // m_matrix_length][minimum_val % m_matrix_length], matrix[n_matrix_length - 1][m_matrix_length - 1] = matrix[n_matrix_length - 1][m_matrix_length - 1], matrix[minimum_val // m_matrix_length][minimum_val % m_matrix_length]

print("changed matrix: ")

for row in matrix:
    print(' '.join(map(str, row)))
