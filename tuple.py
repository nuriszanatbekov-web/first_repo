"""Кортежи (tuple):

Упорядоченные неизменяемые последовательности.
Примеры: """


my_tuple = (1, 'apple', 3.14)


#count(): Вовзраешат количество ыхождений элемента в 
#кортеже.


my_tuple = (1, 2, 3, 4)
count_2 = my_tuple.count(2)   #count_2 = 2



# index(): Возврашает индекс первого вхождения элемента в кортеже.


items = ('apple', 'banana', 'apple', 'orange')
index_banana = items.index('banana')  # index_banana = 1