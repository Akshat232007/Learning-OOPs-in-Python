# write a program to display a/b where a and b are integers. if b = 0 , display infinte by handling the "Zero division error"


a = int(input("Enter a number : "))
b = int(input("Enter 2nd number : "))

if b == 0:
    raise ZeroDivisionError("infinite (not defined)")
else:
    print(a/b)