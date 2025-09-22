# "Словарь (Dict):"

# # Набор пар ключ-значение.
# # Примеры:



# my_dict = {
#     'name' : 'John',
#     'age': 25,
#     'city': 'New York'
#     }


# #Keys(): Вщзврашает все ключи слоаваряю

# my_dict = {'name': 'John', 'age': 25, 'city': 'New York'}
# all_keys = my_dict.keys() # all_keys = ['name', 'age' 'city']


# #values(): Возвращает все значение словаря.


# data = {"x": 10, 'y':20, 'z': 30}
# all_values = data.values()  #all_values = [10, 20, 30]


# #items(): Возвращает все пары ключ значение словаря в виде кортежей.


# my_dict = {'name': 'Alice', 'age': 30, 'city': 'Paris'}
# all_items = my_dict.items() 
  


# #get(): Возвращает значение по ключу; если ключ отсутствует, 
# # Возвращает указанное значение по умолчению.


# person = {'name': 'Bob', 'age':25}
# age = person.get ('age', 0 )
# height = person.get('height', 100)



# #pop(): Удаляет элемент по ключу и возвращает его значение


# data = {'a': 1, 'b': 2, "c": 3}
# value_b = data.pop ('b')






# my_dict = {"name": "Нурис", "age": 16, "city": "Bishkek"}

# del my_dict["age"]

# print(my_dict)




# my_dict = {"brand": "BMW", "model": "X5"}

# my_dict["year"] = 2020

# print(my_dict)




# my_dict = {"a": 1, "b": 2, "c": 3, "d": 4}

# first_two = dict(list(my_dict.items())[:2])

# print(first_two)





# dict1 = {"x": 1, "y": 2}
# dict2 = {"z": 3, "w": 4}

# merged = {dict1, dict2}

# print(merged)




# my_dict = {"fruit": "apple", "color": "red"}

# my_dict["fruit"] = "banana"

# print(my_dict)


