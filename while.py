# Тема цикл while and for 

# while переводиться как пока безконечный цикл 
# for переводиться как для опредленный цикл 

# операторы 
# range, break,continue 

# += инкремент  добавляется единица которые мы добавим 
# -= дикремент  уменьшает на единицу который мы добавим

# 1 Практика с циклом for

# for i in range(20,50):
#     print(i)

# Практика с циклом while

# number = 1 
# while number < 100:
#     print(number)
#     number +=10

# number = 100 
# while number > 1:
#     print(number)
#     number -=10

# Практика бесконечный цикл

# while True:
#     print("Hello python bootkamp - 1")
#     break  # Останавляет цикл

# while True:
#  name = input("Атынды жаз: ")
#  age = input("Жашынды жаз: ")
#  print(name,age)

# Практика с использовванием break and continue цикл for

# for i in range(1,50):
#     if i == 20:
#         break
#     print(i)


# for i in range(1,50):
#     if i == 20:
#         continue
#     print(i)

# pep 8 - стиль кодирование

# number = 

# calculator = 

# name = input("enter name")





# Класснаяя работа


# for i in range(1,21):
#      if i == 20:
#          continue
#      if i % 2 == 0:
#           print(i)
     
# while True:
#     otvet = input("Введите номер операции (+ = 1, - = 2, * = 3, / = 4 ): ")

#     num1 = float(input("Введите первое число: "))
#     num2 = float(input("Введите второе число: "))

#     if otvet == '1':
#         result = num1 + num2
#         print("Результат:", result)
#     elif otvet == '2':
#         result = num1 - num2
#         print("Результат:", result)
#     elif otvet == '3':
#         result = num1 * num2
#         print("Результат:", result)
#     elif otvet == '4':
#         if num2 != 0:
#             result = num1 / num2
#             print("Результат:", result)
#         else:
#             print("Ошибка")
#     else:
#         print("Неверный выбор")