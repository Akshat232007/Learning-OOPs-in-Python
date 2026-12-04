a = 49

def func():
    a = 3 #Here a is an local variable for this function
    print(a)
print(a)  
func()
print(a)

# Output :
# 49
# 3
# 49

b = 22

def func():
    global b
    b = 7 #Here b is the global variable we had defined outside the function , and to access it we had used glabal keyword
    print(b)
print(b)  
func()
print(b)

#Here b is the global variable we had defined outside the function , and to access it we had used glabal keyword
#the value changes in the global, not only for a single function