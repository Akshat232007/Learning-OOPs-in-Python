from functools import reduce


list1 = [1,43,224,54,7]

sum = lambda a, b : a + b
sub = lambda a, b : a - b

print(reduce(sum ,list1))
print(reduce(sub ,list1))


# reduce applies a rolling computation to sequential pair of elements like a recursive function but here all the elements are to be compute.

