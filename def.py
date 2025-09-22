# def main ():
#     a = 5
#     b = 10
#     c = a + b
#     print (c)

# main ()

# f = 10
# h = 39
# g = f + h
# print(g)


# main()



# def func():
#     print('usman dembele')
#     print(45 + 45)


# func ()

# print('Hello')


# func() 


# #аргуменд 

# def main(a, b, c):

#     print(a + b - c)

# main(53, 22, 56)


import random

def game():

    print("Добро пожаловать в игру 'Угадай число'!")
    print("Я загадал число от 1 до 100. Попробуй угадать!")

    secret_number = random.randint(1, 1000)
    attempts = 0
    guesses = []

    while True:
        try:
            guess = int(input("Введи число: "))
            attempts += 1
            guesses.append(guess)

            if guess < secret_number:
                print("Моё число больше!")
            elif guess > secret_number:
                print("Моё число меньше!")
            else:
                print(f"Поздравляю! Ты угадал число {secret_number} за {attempts} попыток 🎉")
                print("Твои попытки:", guesses)
                break
        except ValueError:
            print("Пожалуйста, введи целое число!")
game()









# import random
# import time
# sectors = [
#     "100 очков", "200 очков", "300 очков", "Банкрот", "Пропуск хода",
#     "400 очков", "500 очков", "600 очков", "700 очков", "800 очков",
#     "900 очков", "1000 очков", "Суперприз"
# ]
# print("Добро пожаловать в игру 'Колесо фортуны'!")
# print("Попробуй выиграть как можно больше очков!")
# while True:
#     spin = input("Нажмите Enter, чтобы крутить колесо (или введите 'exit' для выхода): ")
#     time.sleep(3)
#     if spin.lower() == 'exit':
#         print("Игра окончена.")
#         break
#     result = random.choice(sectors)
#     print(f"Выпало: {result}")
#     if result == "Банкрот":
#         print("Упс! Вы потеряли все свои очки!")
#     elif result == "Пропуск хода":
#         print("Вы пропускаете следующий ход.")
#     elif result == "Суперприз":
#         print("Поздравляем! Вы выиграли суперприз!")
#     else:
#         print(f"Вы заработали {result}!")

