while True:
    from random import randint

    money = 1000
    bot_number = randint(1, 10)
    attempts = 1
    while attempts > 0:
        print(f"У вас {money} рублей")
        user_number = int(input("Введите число от 1 до 10: "))
        if user_number < 1 or user_number > 10:
            print("Число вне диапазона, попробуйте снова.")
            continue
        if user_number == bot_number:
            print("Поздравляем! Вы угадали число!")
            money += 100
            print(f"Ваш выигрыш: 100 рублей. Текущий баланс: {money} рублей.")
            break
        else:
            print(f"Вы не угадали. Загаданное число было {bot_number}.")
            money -= 100
            print(f"Ваш проигрыш: 100 рублей. Текущий баланс: {money} рублей.")
            if money <= 0:
                print("У вас закончились деньги. Игра окончена.")
                break
        