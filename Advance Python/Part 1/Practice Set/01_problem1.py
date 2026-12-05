# write a program to open 3 files 1.txt, 2.txt and 3.txt if any these files are not present, a message without exiting
# the program must be printed prompting the same
try:
    with open("Advance Python//Part 1//Practice Set//1.txt","r") as f1:
        print(f1.read())
except Exception as e:
    print(e)
    

try:
    with open("Advance Python//Part 1//Practice Set//2.txt","r") as f2:
        print(f2.read())
except Exception as e:
    print(e)

try:
    with open("Advance Python//Part 1//Practice Set//3.txt", "r") as f3:
        print(f3.read)
except Exception as e:
    print(e)
    
print("Completed")