# DocStrings tells about the functions
def square(n):
    '''Takes in a number n, returns the square of n'''
    print(n**2)
square(5)
print(square.__doc__) # It prints the DocString, it is not ignored like comments rather a special treatment is guven by Python
# docString change karne se program ke output change ho sakte hain but comments change karne se program ke output change nehi hote
# write the DocStrings right below the function name or right above the function body or else DocStrings will be ignored