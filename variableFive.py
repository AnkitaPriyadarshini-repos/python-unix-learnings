x = 10 #Global variable
def my_function():
    global x
    x = 4 # this will change the value of global variable x
    y = 5 #Local Variable
    print(y)
my_function()
print(x) # prints 5
print(y)