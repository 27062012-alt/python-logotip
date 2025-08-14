# class Book:
#     def __init__(self, title, author, year):
#         self.title = title
#         self.author = author
#         self.year = year
#         self.is_borrowed = False  

#     def borrow(self):
#         if not self.is_borrowed:
#             self.is_borrowed = True
#             print(f'Книга "{self.title}" взята.')
#         else:
#             print(f'Книга "{self.title}" занята.')

#     def return_book(self):
#         if self.is_borrowed:
#             self.is_borrowed = False
#             print(f'Книга "{self.title}" возвращена в библиотеку.')
#         else:
#             print(f'Книга "{self.title}" и так была свободна.')

#     def info(self):
#         status = "взята" if self.is_borrowed else "свободна"
#         print(f"Название {self.title} автор {self.author} год {self.year} статус {status}")


# book1 = Book("Белый Пароход", "Чынгыз Айтматов", 1970)
# book1.info()


n = 'Сидел барсук в своей норе и ел картошечку пюре'
print(len(n))
print(n + '.')  
print('pe' in n)          
print(n.count('pe'))        
print(n[-2])                
print(n[1::2])              
print(len(n.split()))  
