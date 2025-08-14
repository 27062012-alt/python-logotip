# Работа с файлами в Python

# Работа с файлами в Python включает открытие, чтение, запись и закрытие файлов.

# Основные режимы работы с файлами:

#   'r': Чтение файла(по умолчанию).
#   'w': Запись в фай л ( новый файл или очищает существующий).
#   'a': Добавление в файлсоздаёт.


# 1 Практика запись в файл

# with open("bootcamp_pro.html","w") as file:
#         file.write("Hello world")


# 2 Практика чтения файла


# with open("bootcamp_pro.html","r") as file:
#         print(file.read())


# 3 Практика добавления файла


# with open("bootcamp_pro.html","a") as file:
#         file.write(" python, javascript")


# Классная работа

# with open("index.html","w") as file:
#         file.write("Python language html and css ")

# with open("index.html","a") as file:
#         file.write("I'm Legend ")

with open("index.html","r") as file:
        print(file.read())