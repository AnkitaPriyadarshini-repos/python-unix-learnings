def average(*numbers):
    #print(type(numbers)) -> this is taken as tuple
    sum=0
    for i in numbers:
        sum = sum+i
    # return 7 -> then the first return statement will be executed and if no return statement is written then numm is shown in output
    return sum / len(numbers)
c = average(5,6,7,1)
print(c)