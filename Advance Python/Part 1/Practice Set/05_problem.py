# Store the multiplication tables generated in problem 3 in a file named tables.txt.

num = int(input("Enter a number : "))
table = [[num, i, num * i] for i in range(1, 11)]
    

with open("Advance Python//Part 1//Practice Set//table.txt", "w") as f:
    for i, item in enumerate(table):
        f.write(f"{item[0]} X {item[1]} = {item[2]}\n")
        
print("Table written in the file , plz open the file to see it.")