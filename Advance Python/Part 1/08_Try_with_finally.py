def main():
    try:
        a = int(input("Enter a  number : "))
        b = int(input("Enter the 2nd number : "))
    
        print(f"Addition of 2 number is : {a + b}")
        print(f"Subtraction of 2 number is : {a - b}")
        return
    
    except Exception as e:
        print(e)
        return
    
    finally:
        print("Function Completed here")
        
main()


# The finally block always executes, regardless of whether
# an exception occurs or a return statement is encountered
# inside the try or except block.

# Even if a return statement is executed, Python first
# executes the finally block and then exits the function.

# It is commonly used for cleanup operations, such as
# closing files or database connections.