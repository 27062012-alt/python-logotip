# Функции в Python помогают организовать и повторно использовать код. 
# Они позволяют разбить программу на логические блоки, 
# чтобы сделать ее более читаемой и удобной в поддержке.
# принимает аргумент и возращает значение то есть результат


# 1 Практика функция

# def name (a,b):
#     print(a + b)
#     print(a * b)
# name(1,2)    # вызов функции


# def name ():
#     print("Привет мир")
# name()


# 2 Работа с аргументом

# def person (name,age,year,tall):
#     return name,age,year,tall

# print(person("Bilal", 13, 2012, 162))


# 3 Практика   args kwargs

# def name(*args):
#     return args

# print(name("malika","rayana","bilal","aruuzat"))

# def name(**kwargs):
#     return kwargs
# print(name(name = "bilal", age = 13, year = 2012))


# 4 Виды ошибки

# nameError: переменный туура эмес берилген
# indexError: индекс туура эмес берилген
# SyntaxError: точка же утур скобка туура эмес берилген
# IndentationError: лишний скобка болсо

def say_hello(*args):
    for name in args:
        print(f"Привет, {name}!")
say_hello("Аруузат", "Раяна", "Малика")                                                          