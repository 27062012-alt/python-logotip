# # Класс и обьект 

# # Класс — это шаблон (структура) для создания объектов.
# # Объекты — это конкретные экземпляры класса, которые имеют свойства (атрибуты) и действия (методы).


#   # 1.  Объединение данных и логики: Свойства и методы объединяются в одном блоке.
#   # 2.  Переиспользование кода: Можно создавать много объектов одного класса.
#   # 3.  Упрощение работы: Код становится структурированным и понятным.
#   # 4.  ООП: Классы — основа объектно-ориентированного программирования (ООП).


# 1 Практика

# class Person:

#     def __init__(self,name,age,year,tall):
#         self.name = name
#         self.age = age
#         self.year = year
#         self.tall = tall

#     def info(self):
#         print(f"Имя персонажа {self.name} возраст {self.age} год рождения {self.year} рост {self.tall}")

# object = Person("Bilal",13,2012,162)
# object.info()



class Tank:
    def __init__(self, name, armor, damage, speed, ammo):
        self.name = name
        self.armor = armor
        self.damage = damage
        self.speed = speed
        self.ammo = ammo

    def info(self):
        print(f"Название танка {self.name} защита {self.armor} урон {self.damage} скорость{self.speed} магазин {self.ammo}")

object = Tank("T-90",120,50,60,5)
object.info()
