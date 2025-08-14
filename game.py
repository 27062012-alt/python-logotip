while True:
    import random

    def get_user_choice():
        choice = input("Выберите (камень, ножницы, бумага): ").lower()
        while choice not in ['камень', 'ножницы', 'бумага']:
            choice = input("Неверный выбор. Пожалуйста, выберите: камень, ножницы или бумага: ").lower()
        return choice

    def get_computer_choice():
        return random.choice(['камень', 'ножницы', 'бумага'])

    def determine_winner(user, computer):
        if user == computer:
            return "Ничья!"
        elif (
            (user == 'камень' and computer == 'ножницы') or
            (user == 'ножницы' and computer == 'бумага') or
            (user == 'бумага' and computer == 'камень')
        ):
            return "Вы выиграли!"
        else:
            return "Вы проиграли!"

    def play():
        print("Добро пожаловать в игру 'Камень, ножницы, бумага'!")
        user_choice = get_user_choice()
        computer_choice = get_computer_choice()

        print(f"\nВы выбрали: {user_choice}")
        print(f"Компьютер выбрал: {computer_choice}")

        result = determine_winner(user_choice, computer_choice)
        print(result)

    if __name__ == "__main__":
        play()