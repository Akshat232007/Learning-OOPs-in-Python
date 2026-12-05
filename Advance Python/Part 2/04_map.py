# map applies a function to all items in an input list

list1 = [1,43,224,54,7]

square = lambda x: x * x

sqlist = map(square,list1)

print(list(sqlist))