l1 = [23,424,76,43,7]

# print(l1)
# index = 0
# for item in l1:
#     print(f"the item in {index} is {item}")
#     index+=1

# Traditional of printing each item of a primitive data structure

#This can be simplified using enumerate function

for index, item in enumerate(l1):
    print(f"the item in {index} is {item}")