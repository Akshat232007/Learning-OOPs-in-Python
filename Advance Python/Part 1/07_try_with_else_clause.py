try:
    a = int(input("Enter a  number : "))
    b = int(input("Enter the 2nd number : "))
    
    print(f"Addition of 2 number is : {a + b}")
    print(f"Subtraction of 2 number is : {a - b}")
    
except Exception as e:
    print(e)
    
else:
    print("Successful Run!")  #when try runs successfully then else block will run.
    
#We use when we want to run sometimes a piece of code when try succcessful.