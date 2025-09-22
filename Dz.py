#dz



# N =int(input('Введите число: '))
# for i in range(0,11):
#     print(f'{i} * {N} = {i * N}')



# N = int(input('Введите число: '))
# i = 1
# while i <= 10:
#     print(f'{i} * {N} = {i * N}')
#     i += 1










#dzzzzz



# lst = [100, 200, 300]
# lst.append(400)
# lst.append(500)
# lst.insert(3, 150)
# print(lst)


# lst = [1, 5, 4, 5, 3, 5, 9, 7]
# lst.remove(5)  
# print(lst)


# fruits = ['лимон', 'киви', 'вишня', 'груша']
# index_cherry = fruits.index('груша')
# print(index_cherry)


# numbers = [7, 2, 4, 1, 8, 0]
# numbers.sort()
# print(numbers)


# numbers = [2, 4, 6, 8, 10, 12, 14, 16]
# even_index_elements = numbers[::2] 
# print(even_index_elements)




#dz



# text = "Сидел барсук в своей норе и ел картошечку пюре"
# print("1) Длина строки:", len(text))
# print("2) После сложения:", text + ".")
# print("3) Входит ли 'ре':", "ре" in text)
# print("4) Количество вхождений 'ре':", text.count("ре"))
# print("5) Предпоследний символ:", text[-2])






# dzz

# age = int(input("Жашыңызды жазыңыз: "))
# day = int(input("Аптанын күнүн жазыңыз (1-дүйшөмбү ... 7-жекшемби): "))

# if age < 7:
#     ticket = 0
# elif 7 <= age < 18:
#     ticket = 100
# elif 18 <= age <= 60:
#     ticket = 200
# else:
#     ticket = 50

# if day in [6, 7]:
#    ticket = ticket / 2

# print(f"Билеттин баасы: {ticket} сом")








#dzzz




def calc_discount(price, discount):
    if discount > 50:
        print("Скидка слишком большая!")
        return price
    return price - (price * discount // 100)

price = int(input("Товар баасын киргизиңиз (сом): "))
discount = int(input("Скидканы киргизиңиз (%): "))

final_price = calc_discount(price, discount)

if final_price == price and discount > 50:
    print(f"Эски баа: {price} сом → Жаңы баа: {final_price} сом (скидка колдонулган жок)")
else:
    print(f"Эски баа: {price} сом → Жаңы баа: {final_price} сом (скидка: {discount}%)") 