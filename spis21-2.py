'''Напишите программу, которая вычисляет арифметическое выражение, введённое
в виде символьной строки. Выражение содержит только целые числа и знаки
арифметических действий: сложения, вычитания, умножения и деления. Деление
выполняется с отбрасыванием остатка. '''

while True:
    try:
        expression = input("enter expression (every element divide by space) - ")
        expression_elements = list(expression.split())

        if len(expression_elements) != 3:
            print("invalid expression")
            continue

        expression_elements[0] = float(expression_elements[0])
        expression_elements[2] = float(expression_elements[2])

        if (expression_elements[1] != '*') and (expression_elements[1] != '+') and (expression_elements[1] != '-') and (expression_elements[1] != '/'):
            print("invalid expression")
            continue

        break
    except ValueError:
        print("invalid expression")

value_first = expression_elements[0]
value_second = expression_elements[2]

match expression_elements[1]:
    case "+":
        print(value_first + value_second)
    case "-":
        print(value_first - value_second)
    case "*":
        print(value_first * value_second)
    case "/":
        print(value_first // value_second)
