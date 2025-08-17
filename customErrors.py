# To raise an error at a particular action then we can use raise keywords and throw custom errors
a = int(input("Enter any value between 5 and 9: "))
if(a<5 and a>9):
    raise ValueError("Value should be between 5 and 9.")