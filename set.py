# #""" Множество (set):

# #Неупорядоченнеы коллекции уникальных элементов.
# # Приммеры:


# my_set = {1, 2, 'apple', 3.14}


# # #add(): Добавлает элементов в множество.

# my_set = {1, 2, 3,}
# my_set.add(4) # my_set = {1, 2, 3, 4,}



# # #remove(): Удаляет элемент  из множества; если элемента нет, вызывает 


# numbers = {1, 2, 3, 4}
# numbers.remove(3)  # numbers = {1, 2, 3,}



# # #union(): Объуденение двух множеств


# set1 = {1, 2, 3}
# set2 = {3, 4, 5}
# union_set = set1.union(set2)   #union_set = {1, 2, 3, 4, 5,}


# # #intersection():  Пересечение двух множеств.


# a = {1, 2, 3, 4}
# b = {3, 4, 5, 6}
# intersection_set = a.intersection(b)    # intersection_set (3,4)




# # #pop (): Удаляет и возвращает случайный элемент из множества


# colors = {'red', 'green', 'blue'}
# removed_color = colors.pop()    #removed_color is a random element




# # #discart ():  Удаляет элемент из множества если он присутсвует.


# my_set = {1, 2, 3}
# my_set.discard(2)  #my_set = {1, 3❤️}




#задача


# set1 = {1, 2, 3, 4}
# set2 = {3, 4, 5, 6}
# union_set = set1.union(set2)   
# print("Объединение множеств:", union_set)






# set1 = {1, 2, 3, 4, 5}
# set2 = {3, 4, 5, 6, 7}
# intersection = set1 , set2   
# print("Пересечение множеств:",set1.intersection(set2))



my_set = {1, 2, 3, 4, 5}
my_set.discard(3)
print(my_set)

