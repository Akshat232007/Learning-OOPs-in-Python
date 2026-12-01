try:
    a = int(input("Enter a  number : "))
    b = int(input("Enter the 2nd number : "))
    
    print(f"Addition of 2 number is : {a + b}")
    print(f"Subtraction of 2 number is : {a - b}")
    
except Exception as e:
    print(e)
    
print("Program A Ends")

#in try and except whenever there is an error detected it stops the whole program under try and runs except
#and other block of code

A = input("Enter a number : ")
B = input("Enter the second number : ")

if B == "0":
    raise ZeroDivisionError("Hey our program is not meant to divide numbers by zero.")

elif not (A.isdigit() and B.isdigit()):
    raise ValueError("The program needs integers, not strings.")

else:
    A = int(A)
    B = int(B)

    print(f"The Division a / b is {A / B}")
    print("Program B ends here.")
    

#in raise whenever an error is raised it crashes the whole program.