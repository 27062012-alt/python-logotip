otvet = input("Введите номер операции (+ = 1, - = 2, * = 3, / = 4 ): ")
num1 = float(input("Введите первое число: "))
num2 = float(input("Введите второе число: "))
if otvet == '1':
    result = num1 + num2
    print("Результат:", result)
elif otvet == '2':
    result = num1 - num2
    print("Результат:", result)
elif otvet == '3':
    result = num1 * num2
    print("Результат:", result)
elif otvet == '4':
    if num2 != 0:
        result = num1 / num2
        print("Результат:", result)
    else:
        print("Ошибка")
else:
    print("Неверный выбор")
