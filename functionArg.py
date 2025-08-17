def average(a=9,b=1):
    print("The average is", (a+b)/2)
average(1,5) # Default arguments
#average(5) here a value is 5 and b value is 1
#average(b=9)
#average(b=9,a=21) # Keyword arguments -> hence the order in which arguments are passed does not matter
#average(a=21) # Required arguments
def average(a,b,c=1):
    print("The average is", (a+b+c)/2)
average(1,5) # here a and b are required arguments

def name(fname, mname = "John" , lname = "Watson"):
    print("Hello ,", fname, mname, lname)
name ("Amy" , "Agarwal" , "Jain")

def average(*numbers):
    #print(type(numbers)) -> this is taken as tuple
    sum=0
    for i in numbers:
        sum = sum+i
    print("Average is: ", sum/len(numbers))
average(5,6,7,1)

def name(**name):
    #print(type(name))
    print("Hello ,", name["fname"], name["mname"] , name["lname"]) # here type of name is taken as dictionary
name(mname = "Buchanan" , lname = "Barles" , fname = "James")