name = input("Введите своё имя: ")


with open("users.txt", "a", encoding="utf-8") as file:
    file.write(name + "\n")


print("\nСписок всех пользователей:")


with open("users.txt", "r", encoding="utf-8") as file:
    users = file.readlines()
    for user in users:
        print(user.strip())