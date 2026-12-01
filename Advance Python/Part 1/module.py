def myfunc():
    print("Hii, How are you?")
    
print(__name__)
# if we run print(__name__) here we will get the __main__ name where this file is being imported
# if we run this in the file in which we have imported this file, we will get the name if this File


# When we run a Python file directly, Python assigns "__main__"
# to its special variable __name__.

# When another Python file imports this file, __name__ gets
# the module name (usually the filename without .py).

# Therefore, if __name__ == "__main__" ensures that the code
# inside this block executes only when this file is run directly,
# and not when it is imported into another file.

if __name__ == "__main__":
    print("We are directly running this code")
    myfunc()