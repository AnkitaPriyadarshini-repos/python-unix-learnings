# Whenever we start a loop we want it to stop & exit at a specified spot -> so we use break statements
# And sometimes we want to skip a particular iteration of a loop -> so we use continue statements
for i in range(12):
    if(i==10):
        break
    print("5 x", i+1, "=", 5 * (i+1))
print("Loop ko chod kar nikal gaya.")   
# Break means "Exit the loop"
#Continue means "Exit the iteration"