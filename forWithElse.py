# Can else can only be used with if -> else can used with for loop and while loop
# The else block appears after the body of the loop
# The statements in the else block will be executed after all iterations are completed
# The program exists the loop only after the else block is executed
# That means when all the values of for and which blovk are exhausted then then else block is executed
for i in range(5):
    print(i)
else:
    print("Sorry no i")

for i in []: # Empty list so it goes to else part
    print(i)
else:
    print("Sorry no i")

for i in range(6):
    print(i)
    if i == 4:
        break # else will not be successfully executed as loop khatam nehi hua, loop break hua hain
else:
    print("Sorry no i")

# Let's do with while loop 
i = 0
while i<7:
    print(i)
    i = i+1
    if i == 4:
        break
else:
    print("Sorry no i")

i = 0
while i<7:
    print(i)
    i = i+1
else:
    print("Sorry no i")

for x in range(5):
    print("iteration no {} in for loop".format(x+1))
else:
    print("else block in loop")
print("Out of the loop")