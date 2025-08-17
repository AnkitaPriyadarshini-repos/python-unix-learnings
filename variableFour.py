x = 10 #Global variable
def my_function():
    y = 5 #Local Variable
    print(y)
my_function()
print(x)
print(y) # this will cause an error because y is a local variable and is not accessible outside of the function
