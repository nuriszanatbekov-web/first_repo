# for i in range (1,101):
#     if i == 50:
#         continue
#     print (i)



# for i in range (1,101):
#     if i == 50:
#         break
#     print(i)



# for i in range(2, 100, 2):
#     print(i)


# sib = int(input('Введите число: '))
# for i in range(-1, sib, +1):
#     print('i' *i)




# import random
# import time
# print('Привет это игра орел и решка')
# time.sleep(3)
# coin = random.randint(1, 2)
# if coin == 1:
#     time.sleep(2)
#     print('Выпало решка')
# elif coin == 2:
#     time.sleep(6)
#     print('Выпало орел')
   








# import random

# print("Добро пожаловать в игру 'Угадай число'!")
# print("Я загадал число от 1 до 100. Попробуй угадать!")

# secret_number = random.randint(1, 100)
# attempts = 0
# guesses = []

# while True:
#     try:
#         guess = int(input("Введи число: "))
#         attempts += 1
#         guesses.append(guess)

#         if guess < secret_number:
#             print("Моё число больше!")
#         elif guess > secret_number:
#             print("Моё число меньше!")
#         else:
#             print(f"Поздравляю! Ты угадал число {secret_number} за {attempts} попыток 🎉")
#             print("Твои попытки:", guesses)
#             break
#     except ValueError:
#         print("Пожалуйста, введи целое число!")




# import random

# print("Добро пожаловать в игру 'Камень, ножницы, бумага'!")
# print("Выберите: камень, ножницы или бумага")

# choices = ["камень", "ножницы", "бумага"]

# while True:
#     player = input("Ваш выбор: ").lower()

#     if player not in choices:
#         print("Нужно выбрать: камень, ножницы или бумага!")
#         continue

#     computer = random.choice(choices)
#     print(f"Компьютер выбрал: {computer}")

#     if player == computer:
#         print("Ничья!")
#     elif (player == "камень" and computer == "ножницы") or \
#          (player == "ножницы" and computer == "бумага") or \
#          (player == "бумага" and computer == "камень"):
#         print("Вы победили! ")
#     else:
#         print("Вы проиграли! ")

#     again = input("Сыграем ещё раз? (да/нет): ").lower()
#     if again != "да":
#         print("Спасибо за игру!")
#         break





