

# coins = 500
# spent = 0
# basket = []  

# prices = {
#     "1": ("яблоко", 20),
#     "2": ("хлеб", 30),
#     "3": ("молоко", 40),
#     "4": ("fanta", 95),
#     "5": ("Spait", 80),
#     "6": ("Albeni", 55),
#     "7": ("стоп", 0)
# }

# print("=== Магазин ===")
# print(f"У тебя {coins} монет.")

# while True:
#     print("Меню:")
#     for key, (item, price) in prices.items():
#         if item != "стоп":
#             print(f"{key}. {item} — {price} монет")
#         else:
#             print(f"{key}. {item} (завершить покупки)")
    
#     choice = input("Выбери номер товара: ").strip()

#     if choice not in prices:
#         print("Такого варианта нет!")
#         continue

#     item, price = prices[choice]

#     if item == "стоп":
#         break

#     if coins >= price:
#         coins -= price
#         spent += price
#         basket.append(item)
#         print(f"✔ Ты купил {item} за {price} монет.")
#         print(f"Остаток: {coins} монет.")
#     else:
#         print("💰 Недостаточно средств!")

# print("=== Итог покупок ===")
# print(f"Ты потратил: {spent} монет")
# print(f"Осталось: {coins} монет")

# if basket:
#     print("Ты купил:", ", ".join(basket))
# else:
#     print("Ты ничего не купил.")






# def is_prime(n):
#     if n < 2:
#         return False
#     for i in range(2, n):
#         if n % i == 0:
#             return False
#     return True

# number = int(input("Сан киргизиниз: "))
# print(is_prime(number))




balance = 1000
correct_pin = "1234"

pin = input("Введите PIN-код: ")
if not pin:
    print("Ошибка: PIN-код не может быть пустым.")
elif pin != correct_pin:
    print("Доступ запрещён: неверный PIN-код.")
else:
    while True:
        print("Выберите действие:")
        print("1. Посмотреть баланс")
        print("2. Снять деньги")
        print("3. Пополнить счёт")
        print("4. Выйти")
        choice = input("Введите номер действия (1-4): ")
        if choice == '1':
            print(f"Ваш баланс: {balance} сом.")
        elif choice == '2':
            try:
                amount = int(input("Введите сумму для снятия: "))
                if amount <= 0:
                    print("Сумма должна быть положительной.")
                elif amount > balance:
                    print("Недостаточно средств.")
                else:
                    balance -= amount
                    print(f"Вы сняли {amount} сом. Новый баланс: {balance} сом.")
            except ValueError:
                print("Ошибка: введите целое число.")
        elif choice == '3':
            try:
                amount = int(input("Введите сумму для пополнения: "))
                if amount <= 0:
                    print("Сумма должна быть положительной.")
                else:
                    balance += amount
                    print(f"Вы пополнили счёт на {amount} сом. Новый баланс: {balance} сом.")
            except ValueError:
                print("Ошибка: введите целое число.")
        elif choice == '4':
            print("Выход из системы. До свидания!")
            break
        else:
            print("Некорректный выбор. Попробуйте снова.")