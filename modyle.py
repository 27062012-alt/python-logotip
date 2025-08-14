# Введение в модули Python: random


# Библиотека random предоставляет функции для генерации случайных чисел.


# 1 Случайное число в диапозоне

# import random
# print(random.randint(1,50))


# 2 Случайное число с плавающей точкой

# import random
# print(random.uniform(1,100))


# 3 Случайный выбор из списка используя функции choice

# import random

# list = ("Bilal","Mairambek","Rayana")
# print(random.choice(list))


# 4 Библиотека time

# import time
# print(time.ctime())

# import time 

# while True:
#     print(time.ctime())
#     time.sleep(1)

# 3 pyfiglet работа с шрифтами     pip install pyfiglat

# import pyfiglet
# text = "Bilal"
# print(pyfiglet.figlet_format(font = "slant",text = text))
# print(pyfiglet.figlet_format(font = "graffiti",text = text))


# import random

# while True:
#     a = random.randint(1,10)
#     b = int(input("Угадай число от 1 до 10 "))
#     if a == b:
#         print("Вы угадали число!")
#     else:
#         print("Вы не угадали число")    






import pyfiglet
text = "Bilal"
print(pyfiglet.figlet_format(font = "slant",text = text))
print(pyfiglet.figlet_format(font = "graffiti",text = text))
print(pyfiglet.figlet_format(font = "small",text = text))
print(pyfiglet.figlet_format(font = "big",text = text))
print(pyfiglet.figlet_format(font = "3-D",text = text))



# import calendar
# print(calendar.calendar(2025))