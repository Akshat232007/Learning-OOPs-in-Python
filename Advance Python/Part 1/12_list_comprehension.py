list_1 = [3,43,-353,-6,343]

#for loop list comprehension
list_2 = [i for i in range(65, 100)]
print(list_2)

#for loop with if
even_no_list = [list_1[i] for i in range(len(list_1)) if list_1[i] % 2 == 0]
print(even_no_list)

#for loop with else
squared_list = [list_2[i] ** 2  if list_2[i] % 2 else list_2[i]**3 for i in range(len(list_2))]

print(squared_list)

#for loop with if, elif

result = ["Positive" if list_1[i] > 0 else "Zero" if list_1[i] == 0 else "Negative" for i in range(len(list_1))]

print(result)