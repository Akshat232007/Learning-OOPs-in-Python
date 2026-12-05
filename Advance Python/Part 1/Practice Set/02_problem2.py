# write a program to print third, fifth and seventh element from a list using enumerate function.

l = [12,43,1,354567,434,425432,767,4678,5869,3545]

for index, item in enumerate(l):
    if index == 2 or index == 4 or index == 6:
        print(item)