# def name (a,b):
#      print(a + b)
#      print(a * b)
# name(2,2)



# def number(возраст):
#     return "Вход разрешен" if возраст >= 18 else "Вход запрещен"

# print(number(20))
# print(number(15))
# print(number(18))



def найти_четные(список):
    результат = []
    for число in список:
        if число % 2 == 0:
            результат.append(число)
    return результат
print(найти_четные([1, 2, 3, 4, 5, 6]))