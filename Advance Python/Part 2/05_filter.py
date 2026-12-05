list1 = [1,43,224,54,7]

def even(n):
    if (n % 2 == 0):
        return True
    return False

onlyevenlist = filter(even, list1)

print(list(onlyevenlist))