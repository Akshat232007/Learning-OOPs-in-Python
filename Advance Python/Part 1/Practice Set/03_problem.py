# write a list comprehension to print a list which contains them multiplication table of a user entered numebr.

while True:
    num = int(input("Enter a number : "))
    table = [[num, i, num * i] for i in range(1, 11)]
    
    for i, item in enumerate(table):
        print(f"{item[0]} X {item[1]} = {item[2]}")
        
#here enumerate store 2 values index and value.